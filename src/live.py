"""Bygger den riktiga sajten till en egen mapp, för Cloudflare Workers (grenen "live", statiska filer i public/).

    python3 src/live.py MAPP

- /sida/index.html blir /sida.html: då svarar Cloudflare direkt på /sida, samma adresser som på Wix.
- Gamla adresser hanteras av _redirects (riktiga 301).
- 404.html måste finnas, annars visar Cloudflare startsidan för felaktiga adresser.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEEP = ["index.html", "assets", "media", "blog", "post", "robots.txt", "sitemap.xml", "llms.txt", "_redirects"]
HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin

/assets/*
  Cache-Control: public, max-age=600

/media/*
  Cache-Control: public, max-age=2592000

/media/*.pdf
  ! Cache-Control
  Cache-Control: public, max-age=600

https://:worker.:account.workers.dev/*
  X-Robots-Tag: noindex
"""


WRANGLER = """{
  "$schema": "https://unpkg.com/wrangler/config-schema.json",
  "name": "nicklaskarpaty",
  "compatibility_date": "2026-12-01",
  "workers_dev": true,
  "preview_urls": false,
  "main": "./worker.js",
  "assets": {
    "directory": "./public",
    "binding": "ASSETS",
    "run_worker_first": ["/media/hero.mp4", "/media/hero-1080.mp4"],
    "html_handling": "auto-trailing-slash",
    "not_found_handling": "404-page"
  }
}
"""

WORKER = """// Bara för bakgrundsfilmen: Safari och alla webbläsare på iPhone kräver att video kan hämtas i delar
// (Range, svar 206). Cloudflares filservering skickar annars alltid hela filen.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(new Request(request.url, { method: "GET" }));
    if (res.status !== 200 || !res.body) return res;
    const buf = await res.arrayBuffer();
    const size = buf.byteLength;
    const headers = new Headers(res.headers);
    headers.set("Accept-Ranges", "bytes");
    const m = /^bytes=(\\d*)-(\\d*)$/.exec(request.headers.get("Range") || "");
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
"""


def main(top):
    os.makedirs(top, exist_ok=True)
    with open(os.path.join(top, "wrangler.jsonc"), "w") as fh:
        fh.write(WRANGLER)
    with open(os.path.join(top, "worker.js"), "w") as fh:
        fh.write(WORKER)
    out = os.path.join(top, "public")
    shutil.rmtree(out, ignore_errors=True)
    tmp = os.path.join(tempfile.mkdtemp(), "site")
    shutil.copytree(ROOT, tmp, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    subprocess.run([sys.executable, "src/build.py", "--live"], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
    old = {line.split()[0] for line in open(os.path.join(tmp, "_redirects")) if line.strip()}
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(tmp):
        src = os.path.join(tmp, f)
        if f in ("assets", "media"):
            shutil.copytree(src, os.path.join(out, f), dirs_exist_ok=True)
        elif os.path.isfile(src) and f in KEEP:
            shutil.copy(src, out)
    for d, _, files in os.walk(tmp):
        rel = os.path.relpath(d, tmp)
        if "index.html" not in files or rel == "." or "/" + rel in old:
            continue
        with open(os.path.join(d, "index.html"), encoding="utf-8") as fh:
            if 'content="noindex, nofollow"' in fh.read():
                continue  # Byggd för testadressen (till exempel ett utkast), ska inte ut på riktiga sajten
        dst = os.path.join(out, rel + ".html")
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(d, "index.html"), dst)
    os.replace(os.path.join(out, "404-sida.html"), os.path.join(out, "404.html"))
    with open(os.path.join(out, "_headers"), "w") as fh:
        fh.write(HEADERS)


if __name__ == "__main__":
    main(os.path.abspath(sys.argv[1]))
