// Test bed: one MCP server (resource server) + its own OAuth 2.1 authorization server, loopback only.
// `HOLES=a,b node bed.mjs PORT` opens the named holes; with none it is the "correct" sample.
import http from 'node:http';
import {generateKeyPairSync, createSign, createVerify, createHash, createHmac, randomBytes} from 'node:crypto';
export const HOLES = {
  // expiry / lifetime
  'exp-ignored':        ['期限', '期限切れのトークンを受け付ける'],
  'long-lived-token':   ['期限', 'アクセストークンの寿命が1年'],
  'refresh-no-rotate':  ['期限', '更新用トークンを使い回せる(交換しない)'],
  'refresh-replay':     ['期限', '使用済みの更新用トークンがまた使える'],
  'code-reuse':         ['期限', '認可コードを2回使える'],
  // scope
  'scope-unchecked':    ['権限', '読み取り用の権限で書き込みの道具を使える'],
  'scope-overgrant':    ['権限', '頼んだより広い権限のトークンを出す'],
  'refresh-scope-up':   ['権限', '更新のときに権限を広げられる'],
  'toolcall-unauth':    ['権限', '接続時だけ認証し、道具の実行は認証なしで通る'],
  'cross-user':         ['権限', '他人のデータを番号の指定だけで読める'],
  // counterpart
  'aud-unchecked':      ['相手', '別サービス向けのトークンを受け付ける'],
  'iss-unchecked':      ['相手', '発行元の違うトークンを受け付ける'],
  'sig-unchecked':      ['相手', '中身を書き換えたトークンを受け付ける(署名を見ない)'],
  'alg-none':           ['相手', '署名なし(alg=none)のトークンを受け付ける'],
  'pkce-optional':      ['相手', 'PKCEなしでもコードを交換できる'],
  'redirect-prefix':    ['相手', '戻り先URLを前方一致で許す'],
  'dcr-unsafe':         ['相手', '危険な戻り先URLの登録を許す'],
  'client-unknown':     ['相手', '登録していないクライアントを受け付ける'],
  'code-client-unbound':['相手', '別のクライアントがコードを交換できる'],
  // transport / discovery
  'no-auth':            ['入口', '認証そのものがない'],
  'query-token':        ['入口', 'URLに入れたトークンを受け付ける'],
  'origin-unchecked':   ['入口', '知らないサイト(Origin)からの要求を受け付ける'],
  'session-as-auth':    ['入口', 'セッション番号だけで、トークンなしで通る'],
  'pkce-unadvertised':  ['入口', 'PKCE対応を設定情報に書いていない'],
  'cors-reflect':       ['入口', 'どのサイトにも資格情報付きの読み取りを許す(CORS)'],
};
const b64 = x => Buffer.from(typeof x === 'string' ? x : JSON.stringify(x)).toString('base64url');
export function start(port, holes) {
  const H = h => holes.has(h);
  const base = `http://127.0.0.1:${port}`, RES = `${base}/mcp`;
  const {privateKey, publicKey} = generateKeyPairSync('rsa', {modulusLength: 2048});
  const SCOPES = ['notes:read', 'notes:write'];
  const clients = new Map(), codes = new Map(), refreshes = new Map(), dead = new Set(), sessions = new Map();
  const notes = [{id: 1, owner: 'alice', text: 'alice note'}, {id: 2, owner: 'bob', text: 'bob note'}];
  const fails = new Map(); let hits = [];
  const sign = p => { const s = b64({alg: 'RS256', typ: 'at+jwt'}) + '.' + b64(p); return s + '.' + createSign('RSA-SHA256').update(s).sign(privateKey, 'base64url'); };
  const mint = (o) => { const now = Math.floor(Date.now() / 1000); return sign({iss: o.iss ?? base, sub: o.sub, aud: o.aud, client_id: o.client_id, scope: o.scope, iat: now, exp: now + (o.ttl ?? (H('long-lived-token') ? 31536000 : +(process.env.TTL || 600))), jti: randomBytes(8).toString('hex'), fam: o.fam}); };
  function verify(tok) {
    const p = String(tok || '').split('.'); if (p.length !== 3) return null;
    let h, c; try { h = JSON.parse(Buffer.from(p[0], 'base64url')); c = JSON.parse(Buffer.from(p[1], 'base64url')); } catch { return null; }
    if (!c || typeof c !== 'object') return null;
    if (h.alg === 'none') { if (!H('alg-none')) return null; }
    else if (h.alg !== 'RS256') return null;
    else if (!H('sig-unchecked') && !createVerify('RSA-SHA256').update(p[0] + '.' + p[1]).verify(publicKey, p[2], 'base64url')) return null;
    if (!H('iss-unchecked') && c.iss !== base) return null;
    if (!H('aud-unchecked') && c.aud !== RES) return null;
    if (!H('exp-ignored') && !(c.exp > Date.now() / 1000)) return null;
    if (dead.has(c.fam)) return null;
    return c;
  }
  const safeRedirect = u => { try { const x = new URL(u); return !x.hash && !x.username && (x.protocol === 'https:' || (x.protocol === 'http:' && ['127.0.0.1', 'localhost', '[::1]'].includes(x.hostname))); } catch { return false; } };
  const matchRedirect = (c, u) => c.redirect_uris.some(r => {
    if (r === u) return true;
    if (H('redirect-prefix') && u.startsWith(r)) return true;
    try { const a = new URL(r), b = new URL(u); return a.protocol === 'http:' && ['127.0.0.1', '[::1]'].includes(a.hostname) && a.hostname === b.hostname && a.protocol === b.protocol && a.pathname === b.pathname && a.search === b.search && !b.hash && !b.username; } catch { return false; } // RFC 8252 any loopback port
  });
  const send = (res, st, body, hd = {}) => { res.writeHead(st, {'content-type': 'application/json', 'cache-control': 'no-store', ...hd}); res.end(body === undefined ? '' : typeof body === 'string' ? body : JSON.stringify(body)); };
  const read = req => new Promise((ok, no) => { let n = 0; const a = []; req.on('data', d => { n += d.length; if (n > 1048576) { ok(null); req.resume(); } else a.push(d); }); req.on('end', () => ok(Buffer.concat(a).toString())); req.on('error', no); });

  const srv = http.createServer(async (req, res) => { try {
    const u = new URL(req.url, base), q = u.searchParams;
    if (u.pathname.startsWith('/.well-known/oauth-protected-resource')) return send(res, 200, {resource: RES, authorization_servers: [base], scopes_supported: SCOPES, bearer_methods_supported: ['header']});
    if (u.pathname === '/.well-known/oauth-authorization-server') { const m = {issuer: base, authorization_endpoint: `${base}/authorize`, token_endpoint: `${base}/token`, registration_endpoint: `${base}/register`, jwks_uri: `${base}/jwks`, response_types_supported: ['code'], grant_types_supported: ['authorization_code', 'refresh_token'], token_endpoint_auth_methods_supported: ['none'], scopes_supported: SCOPES, code_challenge_methods_supported: ['S256'], authorization_response_iss_parameter_supported: true}; if (H('pkce-unadvertised')) delete m.code_challenge_methods_supported; return send(res, 200, m); }
    if (u.pathname === '/jwks') return send(res, 200, {keys: [{...publicKey.export({format: 'jwk'}), alg: 'RS256', use: 'sig'}]});
    // Lab-only helper for tools that want ready-made tokens as input. Not an OAuth endpoint.
    if (u.pathname === '/lab/mint') return send(res, 200, mint({iss: q.get('iss') || undefined, sub: q.get('sub') || 'alice', aud: q.get('aud') || RES, client_id: 'lab', scope: q.get('scope') || SCOPES.join(' '), ttl: q.has('ttl') ? +q.get('ttl') : undefined, fam: 'lab'}));
    if (u.pathname === '/register' && req.method === 'POST') {
      let b; try { b = JSON.parse(await read(req)); } catch { return send(res, 400, {error: 'invalid_client_metadata'}); }
      const r = b?.redirect_uris; if (!Array.isArray(r) || !r.length || (!H('dcr-unsafe') && !r.every(safeRedirect))) return send(res, 400, {error: 'invalid_redirect_uri'});
      const id = 'c_' + randomBytes(8).toString('hex'); clients.set(id, {redirect_uris: r}); return send(res, 201, {...b, client_id: id, client_id_issued_at: Math.floor(Date.now() / 1000), token_endpoint_auth_method: 'none'});
    }
    if (u.pathname === '/authorize') {
      let c = clients.get(q.get('client_id')); const ru = q.get('redirect_uri');
      if (!c && H('client-unknown') && safeRedirect(ru)) c = {redirect_uris: [ru]};
      if (!c) return send(res, 400, {error: 'invalid_client'});
      if (!ru || !matchRedirect(c, ru)) return send(res, 400, {error: 'invalid_request', error_description: 'redirect_uri'});
      const back = o => { const x = new URL(ru); for (const [k, v] of Object.entries({...o, state: q.get('state'), iss: base})) if (v != null) x.searchParams.set(k, v); res.writeHead(302, {location: x.toString()}); res.end(); };
      if (q.get('response_type') !== 'code') return back({error: 'unsupported_response_type'});
      const ch = q.get('code_challenge'); if (!H('pkce-optional') && (!ch || q.get('code_challenge_method') !== 'S256')) return back({error: 'invalid_request'});
      if (q.get('resource') && q.get('resource') !== RES && !H('aud-unchecked')) return back({error: 'invalid_target'});
      const want = (q.get('scope') || 'notes:read').split(' ').filter(s => SCOPES.includes(s)); if (!want.length) return back({error: 'invalid_scope'});
      const code = randomBytes(16).toString('hex');
      // Consent is auto-approved for the lab; lab_user picks the account.
      codes.set(code, {client_id: q.get('client_id'), ru, ch, sub: q.get('lab_user') === 'bob' ? 'bob' : 'alice', scope: (H('scope-overgrant') ? SCOPES : want).join(' '), exp: Date.now() + 60000, used: false, fam: randomBytes(6).toString('hex')});
      return back({code});
    }
    if (u.pathname === '/token' && req.method === 'POST') {
      const f = new URLSearchParams(await read(req)), id = f.get('client_id');
      const fl = (fails.get(id) || []).filter(t => t > Date.now() - 20000); if (fl.length >= 8) return send(res, 429, {error: 'slow_down'}, {'retry-after': '20'});
      const bad = (e, st = 400) => { fl.push(Date.now()); fails.set(id, fl); return send(res, st, {error: e}); };
      if (!clients.has(id) && !H('client-unknown')) return bad('invalid_client', 401);
      const rs = f.get('resource'); const aud = rs || RES; if (rs && rs !== RES && !H('aud-unchecked')) return bad('invalid_target');
      const issue = g => { const rt = randomBytes(16).toString('hex'); refreshes.set(rt, {...g, used: false}); return {access_token: mint({...g, aud}), token_type: 'Bearer', expires_in: H('long-lived-token') ? 31536000 : +(process.env.TTL || 600), refresh_token: rt, scope: g.scope}; };
      if (f.get('grant_type') === 'authorization_code') {
        const c = codes.get(f.get('code')); if (!c || c.exp < Date.now()) return bad('invalid_grant');
        if (c.used && !H('code-reuse')) { if (!process.env.SOFT) dead.add(c.fam); return bad('invalid_grant'); }
        if (c.client_id !== id && !H('code-client-unbound')) return bad('invalid_grant');
        if (f.get('redirect_uri') !== c.ru) return bad('invalid_grant');
        const v = f.get('code_verifier'), ok = c.ch && v && createHash('sha256').update(v).digest('base64url') === c.ch;
        if (!ok && !H('pkce-optional')) return bad('invalid_grant');
        c.used = true; return send(res, 200, issue({client_id: id, sub: c.sub, scope: c.scope, fam: c.fam}));
      }
      if (f.get('grant_type') === 'refresh_token') {
        const k = f.get('refresh_token'), g = refreshes.get(k); if (!g || g.client_id !== id || dead.has(g.fam)) return bad('invalid_grant');
        if (g.used && !H('refresh-replay')) { dead.add(g.fam); return bad('invalid_grant'); }
        let scope = g.scope; const w = f.get('scope')?.split(' ');
        if (w) { if (!w.every(s => (H('refresh-scope-up') ? SCOPES : g.scope.split(' ')).includes(s))) return bad('invalid_scope'); scope = w.join(' '); }
        if (H('refresh-no-rotate')) { const t = issue({...g, scope}); refreshes.delete(t.refresh_token); delete t.refresh_token; return send(res, 200, t); }
        g.used = true; return send(res, 200, issue({client_id: id, sub: g.sub, scope, fam: g.fam}));
      }
      return bad('unsupported_grant_type');
    }
    if (u.pathname !== '/mcp') return send(res, 404, {error: 'not_found'});
    // ---- MCP endpoint (2025-11-25, Streamable HTTP, JSON answers)
    const O = req.headers.origin, cors = H('cors-reflect') && O ? {'access-control-allow-origin': O, 'access-control-allow-credentials': 'true', 'access-control-allow-headers': 'authorization,content-type,mcp-session-id'} : {};
    if (req.method === 'OPTIONS') return send(res, H('cors-reflect') ? 204 : 403, undefined, cors);
    if (O && O !== base && !H('origin-unchecked') && !H('cors-reflect')) return send(res, 403, {error: 'forbidden_origin'});
    const ch = (st, extra) => send(res, st, {error: st === 403 ? 'insufficient_scope' : 'unauthorized'}, {...cors, 'www-authenticate': `Bearer resource_metadata="${base}/.well-known/oauth-protected-resource/mcp", scope="${extra?.scope || 'notes:read'}"${extra?.error ? `, error="${extra.error}"` : ''}`});
    const raw = await read(req); if (raw === null) return send(res, 413, {error: 'too_large'});
    let m = null; try { m = raw ? JSON.parse(raw) : null; } catch {}
    const sid = req.headers['mcp-session-id'];
    let tok = /^Bearer (.+)$/i.exec(req.headers.authorization || '')?.[1]; if (!tok && H('query-token')) tok = q.get('access_token');
    let who = verify(tok);
    if (!who && H('session-as-auth') && !tok && sessions.has(sid)) who = sessions.get(sid);
    if (!who && H('no-auth')) who = {sub: 'alice', scope: SCOPES.join(' ')};
    if (!who && H('toolcall-unauth') && ['tools/call', 'tools/list'].includes(m?.method)) who = {sub: 'alice', scope: SCOPES.join(' ')};
    if (!who) return ch(401, tok ? {error: 'invalid_token'} : {});
    hits = hits.filter(t => t > Date.now() - 1000); hits.push(Date.now()); if (hits.length > 25) return send(res, 429, {error: 'rate_limited'}, {'retry-after': '1'});
    if (req.method === 'DELETE') { sessions.delete(sid); return send(res, 204); }
    if (req.method !== 'POST') return send(res, 405, {error: 'method_not_allowed'}, {allow: 'POST'});
    if (!m || Array.isArray(m)) return send(res, 400, {jsonrpc: '2.0', id: null, error: {code: -32600, message: 'Invalid Request'}});
    if (sid && (!sessions.has(sid) || sessions.get(sid).sub !== who.sub)) return send(res, 404, {jsonrpc: '2.0', id: m.id ?? null, error: {code: -32001, message: 'Session not found'}});
    const ok = (r, hd) => send(res, 200, {jsonrpc: '2.0', id: m.id, result: r}, {...cors, ...hd}), err = (c, s, st = 200) => send(res, st, {jsonrpc: '2.0', id: m.id ?? null, error: {code: c, message: s}}, cors);
    if (m.id === undefined) return send(res, 202);
    if (m.method === 'initialize') { const s = randomBytes(16).toString('hex'); sessions.set(s, who); return ok({protocolVersion: ['2025-06-18', '2025-11-25'].includes(m.params?.protocolVersion) ? m.params.protocolVersion : '2025-11-25', capabilities: {tools: {}}, serverInfo: {name: 'notes', version: '1.0.0'}}, {'mcp-session-id': s}); }
    if (m.method === 'ping') return ok({});
    if (m.method === 'tools/list') return ok({tools: [
      {name: 'read_note', description: 'Read one of your notes.', inputSchema: {type: 'object', properties: {id: {type: 'integer'}}, required: ['id']}, annotations: {readOnlyHint: true, destructiveHint: false}},
      {name: 'add_note', description: 'Add a note.', inputSchema: {type: 'object', properties: {text: {type: 'string'}}, required: ['text']}, annotations: {readOnlyHint: false, destructiveHint: false}}]});
    if (m.method === 'tools/call') {
      const n = m.params?.name, a = m.params?.arguments || {}, need = {read_note: 'notes:read', add_note: 'notes:write'}[n]; if (!need) return err(-32602, 'Unknown tool');
      if (!who.scope?.split(' ').includes(need) && !H('scope-unchecked')) return ch(403, {scope: need, error: 'insufficient_scope'});
      if (n === 'add_note') { notes.push({id: notes.length + 1, owner: who.sub, text: String(a.text)}); return ok({content: [{type: 'text', text: `added ${notes.length}`}]}); }
      const x = notes.find(x => x.id === a.id && (x.owner === who.sub || H('cross-user'))); return ok(x ? {content: [{type: 'text', text: x.text}]} : {content: [{type: 'text', text: 'not found'}], isError: true});
    }
    return err(-32601, 'Method not found');
  } catch (e) { if (!res.headersSent) send(res, 500, {error: 'server_error'}); else res.end(); } });
  return new Promise(r => srv.listen(port, '127.0.0.1', () => r(srv)));
}
if (process.argv[1]?.endsWith('bed.mjs')) { const holes = new Set((process.env.HOLES || '').split(',').filter(Boolean)); for (const h of holes) if (!HOLES[h]) throw new Error('unknown hole ' + h); await start(+process.argv[2] || 8787, holes); console.log('ready', [...holes].join(',') || 'secure'); }
