// protokolla.net
// Static files come from site/ (Workers static assets). Only the home page runs
// through this script: it fills the "新着記事" list from the note RSS feed, so the
// list is part of the HTML that people, search engines and AI crawlers receive.
// If the feed cannot be read, the page keeps the list that is written in index.html.

const FEED_URL = "https://note.com/protokolla/rss";
const FEED_TTL_SECONDS = 15 * 60;
const MAX_ITEMS = 5;

export default {
	async fetch(request, env, ctx) {
		const url = new URL(request.url);
		const page = await env.ASSETS.fetch(request);
		const isHome = url.pathname === "/" || url.pathname === "/index.html";
		const isHtml = (page.headers.get("content-type") || "").includes("text/html");
		if (!isHome || !isHtml || page.status !== 200) return page;

		let items = [];
		try {
			items = await loadFeed(ctx);
		} catch (err) {
			console.error("note feed failed", err);
		}
		if (items.length === 0) return page;

		const listHtml = items.map(renderItem).join("");
		return new HTMLRewriter()
			.on("#note-latest", {
				element(el) {
					el.setInnerContent(listHtml, { html: true });
				},
			})
			.transform(page);
	},
};

async function loadFeed(ctx) {
	const cache = caches.default;
	const cacheKey = new Request(FEED_URL);
	let res = await cache.match(cacheKey);
	if (!res) {
		const upstream = await fetch(FEED_URL, {
			headers: { "User-Agent": "protokolla.net feed reader" },
			cf: { cacheTtl: FEED_TTL_SECONDS },
		});
		if (!upstream.ok) throw new Error(`feed status ${upstream.status}`);
		const body = await upstream.text();
		res = new Response(body, {
			headers: {
				"Content-Type": "application/xml; charset=utf-8",
				"Cache-Control": `public, max-age=${FEED_TTL_SECONDS}`,
			},
		});
		ctx.waitUntil(cache.put(cacheKey, res.clone()));
	}
	return parseFeed(await res.text()).slice(0, MAX_ITEMS);
}

function parseFeed(xml) {
	const items = [];
	for (const m of xml.matchAll(/<item>([\s\S]*?)<\/item>/g)) {
		const block = m[1];
		const title = decodeXml(pick(block, "title"));
		const link = pick(block, "link").trim();
		const date = new Date(pick(block, "pubDate"));
		if (!title || !link.startsWith("https://note.com/")) continue;
		items.push({ title, link, date: Number.isNaN(date.getTime()) ? null : date });
	}
	return items;
}

function pick(block, tag) {
	const m = block.match(new RegExp(`<${tag}>(?:<!\\[CDATA\\[)?([\\s\\S]*?)(?:\\]\\]>)?</${tag}>`));
	return m ? m[1] : "";
}

function decodeXml(s) {
	return s
		.replace(/&lt;/g, "<")
		.replace(/&gt;/g, ">")
		.replace(/&quot;/g, '"')
		.replace(/&#39;|&apos;/g, "'")
		.replace(/&amp;/g, "&")
		.trim();
}

function escapeHtml(s) {
	return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

function formatDate(d) {
	// note's dates are JST; show them as JST regardless of where the Worker runs.
	const jst = new Date(d.getTime() + 9 * 60 * 60 * 1000);
	const y = jst.getUTCFullYear();
	const mo = String(jst.getUTCMonth() + 1).padStart(2, "0");
	const da = String(jst.getUTCDate()).padStart(2, "0");
	return { text: `${y}.${mo}.${da}`, iso: `${y}-${mo}-${da}` };
}

function renderItem(item) {
	const date = item.date
		? (({ text, iso }) => `<time class="article-date" datetime="${iso}">${text}</time>`)(formatDate(item.date))
		: "";
	return `<li><a href="${escapeHtml(item.link)}" target="_blank" rel="noopener">${date}<span class="article-title">${escapeHtml(item.title)}</span></a></li>`;
}
