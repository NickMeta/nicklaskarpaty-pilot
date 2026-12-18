"""En enda stillbildsstorlek för hela sajten.

Varje stillbild ligger i en ruta som är 16:9 och lika bred överallt (--still-w i CSS).
- Liggande bilder (ungefär 16:9) fyller rutan.
- Stående bilder läggs två eller tre bredvid varandra i en ruta, så att rutan blir lika stor.
- Nästan kvadratiska bilder (skärmdumpar) visas hela i rutan.
- Övriga format (4:3, 3:2): visas inte på sidor med strikt läge, annars hela i rutan utan beskärning.
"""
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DROPPED = []


def kind(fp):
    try:
        w, h = Image.open(fp).size
    except Exception:
        return "fit"
    r = w / h
    if r < 0.85:
        return "portrait"
    if r < 1.2:
        return "screen"
    if 1.6 <= r <= 2.1:
        return "wide"
    return "odd"


def _tag(url, alt):
    return f'<img src="{url}" alt="{alt}" loading="lazy">'


def cells(items, strict=True):
    """items: lista med (url, alt, filsökväg). Returnerar HTML för en grupp rutor."""
    out, port = [], []

    def flush():
        while port:
            grp = port[:3]
            del port[:3]
            out.append('<div class="still pair">' + "".join(_tag(u, a) for u, a, _ in grp) + "</div>")

    for url, alt, fp in items:
        k = kind(fp)
        if k == "portrait":
            port.append((url, alt, fp))
            continue
        flush()
        if k == "wide":
            out.append(f'<div class="still">{_tag(url, alt)}</div>')
        elif k == "screen":
            out.append(f'<div class="still screen">{_tag(url, alt)}</div>')
        elif strict:
            DROPPED.append(os.path.basename(fp))
        else:
            out.append(f'<div class="still fit">{_tag(url, alt)}</div>')
    flush()
    return "".join(out)


def _path(url, base):
    u = url.split("?")[0]
    if base and u.startswith(base):
        u = u[len(base):]
    return os.path.join(ROOT, u.lstrip("/"))


def stillify(text, base, strict):
    """Byter Wix-gallerier och enstaka bilder i brödtext mot standardrutor."""
    img = r'<img src="([^"]+)" alt="([^"]*)" loading="lazy">'

    def conv(m):
        items = [(u, a, _path(u, base)) for u, a in re.findall(img, m[0])]
        cap = re.search(r"<figcaption>.*?</figcaption>", m[0], re.S)
        html = cells(items, strict)
        if not html:
            return ""
        return '<div class="stills">' + html + (f'<p class="cap">{re.sub("<[^>]+>", "", cap[0])}</p>' if cap else "") + "</div>"

    text = re.sub(r'<div class="gallery">.*?</div>', conv, text, flags=re.S)
    return re.sub(r"<figure>\s*" + img + r"(?:<figcaption>.*?</figcaption>)?\s*</figure>", conv, text, flags=re.S)
