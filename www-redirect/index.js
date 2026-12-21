// Sends every request on www.protokolla.net to the same path on protokolla.net.
export default {
	fetch(request) {
		const url = new URL(request.url);
		url.protocol = "https:";
		url.hostname = "protokolla.net";
		return Response.redirect(url.toString(), 301);
	},
};
