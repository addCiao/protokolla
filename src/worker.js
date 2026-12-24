// protokolla.net
// Static files come from site/ (Workers static assets). Only the home page and the
// article list page run through this script: it fills their article lists from the
// note RSS feed, so the lists are part of the HTML that people, search engines and
// AI crawlers receive.
//
// The RSS feed only carries the newest articles, so every article it has shown is
// also kept in KV (NOTE_ARCHIVE). The lists are built from that archive: an article
// stays listed after it drops out of the feed. If both the feed and the archive are
// unavailable, each page keeps the list written in its HTML.

const FEED_URL = "https://note.com/protokolla/rss";
const FEED_TTL_SECONDS = 15 * 60;
const PAGES = {
	"/": { selector: "#note-latest", limit: 4 },
	"/index.html": { selector: "#note-latest", limit: 4 },
	"/articles/": { selector: "#note-all", limit: 50 },
	"/articles/index.html": { selector: "#note-all", limit: 50 },
};

export default {
	async fetch(request, env, ctx) {
		const url = new URL(request.url);
		const page = await env.ASSETS.fetch(request);
		const target = PAGES[url.pathname];
		const isHtml = (page.headers.get("content-type") || "").includes("text/html");
		if (!target || !isHtml || page.status !== 200) return page;

		let items = [];
		try {
			items = await loadArticles(env, ctx);
		} catch (err) {
			console.error("article list failed", err);
		}
		if (items.length === 0) return page;

		const listHtml = items.slice(0, target.limit).map((item, i) => renderItem(item, i === 0)).join("");
		return new HTMLRewriter()
			.on(target.selector, {
				element(el) {
					el.setInnerContent(listHtml, { html: true });
				},
			})
			.transform(page);
	},
};

const ARCHIVE_KEY = "articles";
const LIST_CACHE_KEY = "https://protokolla.net/__cache/note-articles.json";

// Returns every known article, newest first, as plain objects with a Date.
async function loadArticles(env, ctx) {
	const cache = caches.default;
	const cacheKey = new Request(LIST_CACHE_KEY);
	const cached = await cache.match(cacheKey);
	if (cached) return revive(await cached.json());

	const archived = (await env.NOTE_ARCHIVE.get(ARCHIVE_KEY, "json")) || [];
	let fresh = [];
	try {
		fresh = await fetchFeed();
	} catch (err) {
		console.error("note feed failed", err);
	}

	const merged = merge(archived, fresh.map(toStored));
	if (fresh.length > 0 && JSON.stringify(merged) !== JSON.stringify(archived)) {
		ctx.waitUntil(env.NOTE_ARCHIVE.put(ARCHIVE_KEY, JSON.stringify(merged)));
	}
	// Cache only when the feed answered, so a failed fetch is retried next request.
	if (fresh.length > 0) {
		const res = new Response(JSON.stringify(merged), {
			headers: { "Content-Type": "application/json", "Cache-Control": `public, max-age=${FEED_TTL_SECONDS}` },
		});
		ctx.waitUntil(cache.put(cacheKey, res));
	}
	return revive(merged);
}

async function fetchFeed() {
	const upstream = await fetch(FEED_URL, { headers: { "User-Agent": "protokolla.net feed reader" } });
	if (!upstream.ok) throw new Error(`feed status ${upstream.status}`);
	return parseFeed(await upstream.text());
}

// Newer data for the same link wins (a title or image edited on note updates here).
function merge(archived, fresh) {
	const byLink = new Map(archived.map((a) => [a.link, a]));
	for (const item of fresh) byLink.set(item.link, item);
	return [...byLink.values()].sort((a, b) => (b.date || "").localeCompare(a.date || ""));
}

function toStored(item) {
	return { ...item, date: item.date ? item.date.toISOString() : "" };
}

function revive(stored) {
	return stored.map((a) => ({ ...a, date: a.date ? new Date(a.date) : null }));
}

function parseFeed(xml) {
	const items = [];
	for (const m of xml.matchAll(/<item>([\s\S]*?)<\/item>/g)) {
		const block = m[1];
		const title = decodeXml(pick(block, "title"));
		const link = pick(block, "link").trim();
		const date = new Date(pick(block, "pubDate"));
		const thumb = decodeXml(pick(block, "media:thumbnail")).trim();
		const summary = summarize(pick(block, "description"));
		if (!title || !link.startsWith("https://note.com/")) continue;
		items.push({
			title,
			link,
			date: Number.isNaN(date.getTime()) ? null : date,
			thumb: thumb.startsWith("https://assets.st-note.com/") ? thumb : "",
			summary,
		});
	}
	return items;
}

function pick(block, tag) {
	const m = block.match(new RegExp(`<${tag}>(?:<!\\[CDATA\\[)?([\\s\\S]*?)(?:\\]\\]>)?</${tag}>`));
	return m ? m[1] : "";
}

// The feed's description is the article's opening HTML. Use the paragraph that
// starts with 「ひとことで言うと」 when there is one (every article has this
// summary line), else the first paragraph, as plain text.
function summarize(html) {
	const paragraphs = [...html.matchAll(/<p[^>]*>([\s\S]*?)<\/p>/g)].map((m) =>
		decodeXml(m[1].replace(/<[^>]+>/g, "")).replace(/\s+/g, " ").trim(),
	);
	const lead = paragraphs.find((p) => p.startsWith("ひとことで言うと")) || paragraphs.find((p) => p) || "";
	const text = lead.replace(/^ひとことで言うと[::]\s*/, "");
	return clip(text, 140);
}

// Shorten to about `max` characters, ending on a full sentence when one fits.
function clip(text, max) {
	if (text.length <= max) return text;
	const head = text.slice(0, max);
	const end = head.lastIndexOf("。");
	return end >= 40 ? head.slice(0, end + 1) : `${head}…`;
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

function renderItem(item, first) {
	const date = item.date
		? (({ text, iso }) => `<time class="article-date" datetime="${iso}">${text}</time>`)(formatDate(item.date))
		: "";
	const thumb = item.thumb
		? `<img class="article-card-image" src="${escapeHtml(item.thumb)}" alt="" width="800" height="419" loading="${first ? "eager" : "lazy"}" decoding="async">`
		: `<span class="article-card-image article-card-image--blank" aria-hidden="true">prōtokolla</span>`;
	const summary = item.summary ? `<p class="article-card-summary">${escapeHtml(item.summary)}</p>` : "";
	return `<li class="article-card"><a href="${escapeHtml(item.link)}" target="_blank" rel="noopener">${thumb}<span class="article-card-body">${date}<span class="article-card-title">${escapeHtml(item.title)}</span>${summary}<span class="article-card-cta">noteで読む <span aria-hidden="true">&#8599;</span></span></span></a></li>`;
}
