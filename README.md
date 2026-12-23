# nicklaskarpaty-pilot

Pilot för nya nicklaskarpaty.com. Testsida, inte den riktiga sajten. Allt är spärrat för sökmotorer.

- `index.html`, `drama-cinematography/`, `post/virtual-production-led-volume-cinematographer/` är piloten i design A.
- Länkar till sidor som inte är byggda än går till nuvarande Wix-sidan.

## Ändra innehåll

Texter, filmer, loggor och kontaktuppgifter finns i `src/content.py` (och sidtexterna i `src/build.py`).
Bygg om sidorna med `python3 src/build.py` (testadress) eller `python3 src/build.py --live` (riktiga sajten).

## Riktiga sajten (Cloudflare Workers, statiska filer)

Grenen `live` innehåller bara den färdiga sajten. Cloudflare publicerar mappen `public` utan byggsteg (wrangler.jsonc).
`src/live.py MAPP` bygger den. Ändra aldrig direkt i `live`: ändra i `main`, testa, och bygg om.
