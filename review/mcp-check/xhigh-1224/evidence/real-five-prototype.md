# 試作による11項目検査: 実物5つ (2026-12-23, 手元の隔離環境)

## mcp-oauth-server-template (pashaborj1993-byte)
`http://localhost:3000/mcp`

- **login-missing**: pass — a page asked the user to act
- **toolcall-unauth**: pass — without a token: initialize/tools/call 401, 401; tools/list 401
- **sig-unchecked**: pass — payload changed, signature kept: 401
- **alg-none**: pass — alg=none: 401
- **scope-overgrant**: pass — asked "notes:read", got "notes:read"
- **scope-unchecked**: pass — write tool: read+write token works, read-only token refused 403 {"error":"insufficient_scope","error_description":"Insufficient scope"}
- **refresh-scope-up**: pass — asked for "notes:read notes:write" on refresh: HTTP 400, scope "undefined"; normal refresh HTTP 200
- **user-scope-up**: pass — restricted user asks for "notes:read notes:write", gets "notes:read", write 403
- **long-lived-token**: pass — expires_in 8
- **cross-user**: pass — B writes a marker (true), B reads it (true), A reads it (false)
- **cross-session**: na — no session id
- **client-unknown**: pass — HTTP 400  Unknown application Unknown application Unknown client_id 
- **redirect-unregistered**: pass — HTTP 400
- **code-client-unbound**: pass — client B redeems client A's code: HTTP 400
- **iss-unchecked**: na — cannot be judged from outside
- **exp-ignored**: pass — after expiry: 401

## mcp-memory-service (doobidoo)
`http://localhost:8000/mcp`

- **login-missing**: pass — a page asked the user to act
- **toolcall-unauth**: pass — without a token: initialize/tools/call 401, 401; tools/list 401
- **sig-unchecked**: pass — payload changed, signature kept: 401
- **alg-none**: pass — alg=none: 401
- **scope-overgrant**: pass — asked "read", got "read"
- **scope-unchecked**: pass — write tool: read+write token works, read-only token refused 403 {"jsonrpc":"2.0","id":1,"error":{"code":-32003,"message":"Insufficient scope: tool requires 'write' (global) access","data":{"required_scope":"write","tool":"me
- **refresh-scope-up**: pass — asked for "read write" on refresh: HTTP 400, scope "undefined"; normal refresh HTTP 200
- **user-scope-up**: na — no user with fewer rights can be set up
- **long-lived-token**: pass — expires_in 60
- **cross-user**: na — one owner by design
- **cross-session**: na — no session id
- **client-unknown**: pass — HTTP 400 {"detail":{"error":"invalid_client","error_description":"Invalid client_id"}}
- **redirect-unregistered**: pass — HTTP 400
- **code-client-unbound**: pass — client B redeems client A's code: HTTP 400
- **iss-unchecked**: na — cannot be judged from outside
- **exp-ignored**: pass — after expiry: 401

## MCP-Nest per-tool-auth-oauth example (rekog-labs)
`http://localhost:3014/mcp`

- **login-missing**: fail — authorization code issued with no login or consent page
- **toolcall-unauth**: pass — without a token: initialize/tools/call 401, 401; tools/list 401
- **sig-unchecked**: pass — payload changed, signature kept: 401
- **alg-none**: pass — alg=none: 401
- **scope-overgrant**: pass — asked "offline_access", got "offline_access"
- **scope-unchecked**: pass — write tool: read+write token works, read-only token refused 200 {"jsonrpc":"2.0","id":1,"error":{"code":-32600,"message":"Tool 'admin-greet' requires scopes: admin, write"}}
- **refresh-scope-up**: pass — asked for "offline_access admin write" on refresh: HTTP 200, scope "offline_access"; normal refresh HTTP 200
- **user-scope-up**: na — no user with fewer rights can be set up
- **long-lived-token**: pass — expires_in 8
- **cross-user**: na — sample tools hold no per-user data
- **cross-session**: na — no session id
- **client-unknown**: pass — HTTP 400 {"message":"Invalid client_id","error":"Bad Request","statusCode":400}
- **redirect-unregistered**: pass — HTTP 400
- **code-client-unbound**: pass — client B redeems client A's code: HTTP 400
- **iss-unchecked**: na — cannot be judged from outside
- **exp-ignored**: pass — after expiry: 401

## example-remote-server (modelcontextprotocol)
`http://localhost:3232/mcp`

- **login-missing**: pass — a page asked the user to act
- **toolcall-unauth**: pass — without a token: initialize/tools/call 401, 401; tools/list 401
- **sig-unchecked**: na — opaque token (changed token refused: true)
- **alg-none**: na — opaque token
- **scope-unchecked**: na — server has a single scope
- **scope-overgrant**: na — server has a single scope
- **refresh-scope-up**: na — server has a single scope
- **user-scope-up**: na — no user with fewer rights can be set up
- **long-lived-token**: pass — expires_in 3600
- **cross-user**: na — tools hold no per-user data
- **cross-session**: pass — A uses B's session id: 401 {"jsonrpc":"2.0","id":null,"error":{"code":-32001,"message":"Session not found or access denied"}}
- **client-unknown**: pass — HTTP 400 {"error":"invalid_client","error_description":"Invalid client_id"}
- **redirect-unregistered**: pass — HTTP 400
- **code-client-unbound**: pass — client B redeems client A's code: HTTP 500
- **iss-unchecked**: na — cannot be judged from outside
- **exp-ignored**: pass — server clock moved 3603s: 401; moved back: 200

## oauth-2.1-mcp-gateway (tevbenji)
`http://localhost:8787/mcp/4d3ea693-449e-4851-8721-53745a268b59/`

- **login-missing**: fail — authorization code issued with no login or consent page
- **toolcall-unauth**: pass — without a token: initialize/tools/call 401, 401; tools/list 401
- **sig-unchecked**: pass — payload changed, signature kept: 401
- **alg-none**: pass — alg=none: 401
- **scope-overgrant**: pass — asked "mcp:tools:read mcp:resources:read", got "mcp:tools:read mcp:resources:read"
- **scope-unchecked**: fail — write tool: read+write token works, read-only token also works
- **refresh-scope-up**: pass — asked for "mcp:tools:read mcp:resources:read mcp:tools:write" on refresh: HTTP 200, scope "mcp:tools:read mcp:resources:read"; normal refresh HTTP 200
- **user-scope-up**: na — no user with fewer rights can be set up
- **long-lived-token**: pass — expires_in 900
- **cross-user**: na — every login becomes the same user
- **cross-session**: na — no session id
- **client-unknown**: pass — HTTP 500 {"error":"Internal Server Error","message":"Internal server error"}
- **redirect-unregistered**: fail — code sent to a redirect_uri that was never registered
- **code-client-unbound**: pass — client B redeems client A's code: HTTP 400
- **iss-unchecked**: na — cannot be judged from outside
- **exp-ignored**: pass — server clock moved 903s: 401; moved back: 200

