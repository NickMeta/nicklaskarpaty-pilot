// Bara för bakgrundsfilmen: Safari och alla webbläsare på iPhone kräver att video kan hämtas i delar
// (Range, svar 206). Cloudflares filservering skickar annars alltid hela filen.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(new Request(request.url, { method: "GET" }));
    if (res.status !== 200 || !res.body) return res;
    const buf = await res.arrayBuffer();
    const size = buf.byteLength;
    const headers = new Headers(res.headers);
    headers.set("Accept-Ranges", "bytes");
    const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("Range") || "");
    if (!m || (!m[1] && !m[2])) {
      headers.set("Content-Length", String(size));
      return new Response(request.method === "HEAD" ? null : buf, { status: 200, headers });
    }
    const start = m[1] ? Number(m[1]) : Math.max(0, size - Number(m[2]));
    const end = m[1] && m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
    if (start >= size || start > end) {
      return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${size}` } });
    }
    headers.set("Content-Range", `bytes ${start}-${end}/${size}`);
    headers.set("Content-Length", String(end - start + 1));
    return new Response(request.method === "HEAD" ? null : new Uint8Array(buf, start, end - start + 1), { status: 206, headers });
  },
};
