"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel.

Logo: o wordmark "LASHES GAL & CO. / The Beauty Lounge" é redesenhado em curvas a partir das fontes
Bellefair (LASHES e GAL, com GAL engrossado por contorno, como no original) e Golos Text (linha de baixo),
comparado com o post de 28/10/2026 (docs/ig/09-hd.jpg). Nada é recortado de imagem."""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://lashesgal.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

BELL = TTFont(HERE / "fonts" / "Bellefair-Regular.ttf")
GOLOS = TTFont(HERE / "fonts" / "GolosText.ttf")


def texto(font, s, size, x, y, track=0.0):
    """Converte texto em path SVG (y = linha de base). Devolve (d, largura)."""
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
    k = size / upm; pen = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip(".")); cx = x
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None:
            continue
        tp = TransformPen(pen, (k, 0, 0, -k, cx, y))
        gs[g].draw(tp)
        cx += gs[g].width * k + track
    return pen.getCommands(), cx - x - track


def wordmark(cor_lashes="currentColor", cor_linha="currentColor"):
    d1, w1 = texto(BELL, "LASHES", 60, 0, 60, track=8)
    d2, w2 = texto(BELL, "GAL", 60, w1 + 22, 60, track=4)
    d3, w3 = texto(BELL, "&CO.", 16, w1 + 22 + w2 + 2, 40, track=0.5)
    total = w1 + 22 + w2 + 2 + w3
    d4, w4 = texto(GOLOS, "The Beauty Lounge", 18.5, 0, 0, track=4.4)
    x4 = (w1 + 22 + w2 - w4) / 2
    d4, _ = texto(GOLOS, "The Beauty Lounge", 18.5, x4, 97, track=4.4)
    W = round(total + 2)
    return (f'<svg viewBox="-1 0 {W} 104" aria-hidden="true" class="wm">'
            f'<path d="{d1}" style="fill:{cor_lashes}"/>'
            f'<path d="{d2}" style="fill:{cor_lashes};stroke:{cor_lashes}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="{d3}" style="fill:{cor_lashes}"/>'
            f'<path d="{d4}" style="fill:{cor_linha}"/></svg>'), W


MARCA, MARCA_W = wordmark()

# Monograma dourado da GURIA (o "G" no círculo, como no post de 28/10/2026)
_dg, _wg = texto(BELL, "G", 62, 0, 0)
_dg, _ = texto(BELL, "G", 62, 50 - _wg / 2, 72)
MONO_G = (f'<svg viewBox="0 0 100 100" aria-hidden="true" class="mono"><circle cx="50" cy="50" r="47" fill="#3FC1B5"/>'
          f'<circle cx="50" cy="50" r="44" fill="none" stroke="#C9A36A" stroke-width="2"/>'
          f'<path d="{_dg}" fill="#D9B77E" stroke="#B48A4E" stroke-width=".6"/></svg>')

# favicon: círculo turquesa com as iniciais LG em Bellefair
_dl, _wl = texto(BELL, "LG", 50, 0, 0, track=2)
_dl, _ = texto(BELL, "LG", 50, 50 - _wl / 2, 67, track=2)
FAV = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#2E9C92"/>'
       f'<path d="{_dl}" fill="#fff" stroke="#fff" stroke-width="1.4"/></svg>')

I = {
 "MARCA": MARCA,
 "MONO_G": MONO_G,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>',
 "CAL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "BRILHO": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l1.8 6.2L20 10l-6.2 1.8L12 18l-1.8-6.2L4 10l6.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z" opacity=".7"/></svg>',
 "OLHO": '<svg viewBox="0 0 40 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M3 14c5-6 11-9 17-9s12 3 17 9"/><path d="M8 9.5 6 5.5M13 7 12 2.8M20 6V1.8M27 7l1-4.2M32 9.5l2-4"/><path d="M8 15c3.5 3.6 7.6 5.4 12 5.4s8.5-1.8 12-5.4" opacity=".55"/></svg>',
 "ESTRELA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(FAV, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(wordmark("#2E9C92", "#4A5A58")[0].replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
