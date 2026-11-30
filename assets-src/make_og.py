"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande (wordmark em curvas do build.py), frase do que é, foto real do lounge num arco,
2 selos verdadeiros (Fresha 5.0 com 806 avaliações, prêmio). JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri(); FON = (HERE / "fonts").as_uri()
# só precisamos do wordmark: lê sem rodar o build inteiro
src = (HERE / "build.py").read_text(encoding="utf-8").split("I = {")[0]
ns = {"__file__": str(HERE / "build.py")}; exec(src, ns)
WM = ns["wordmark"]("#ffffff", "#DDF4F0")[0]
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<style>
@font-face{{font-family:Bellefair;src:url({FON}/Bellefair-Regular.ttf)}}
@font-face{{font-family:Golos;src:url({FON}/GolosText.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#0F3F3B;font-family:Golos;color:#fff;position:relative}}
.esq{{position:absolute;left:0;top:0;bottom:0;width:690px;padding:70px 0 0 64px;background:radial-gradient(ellipse 80% 90% at 0% 0%,#1F7A72 0,#0F3F3B 75%)}}
.wm{{width:560px;height:auto;display:block}}
.fio{{width:520px;height:60px;margin:26px 0 0 -6px;color:#48CFC3}}
h1{{font-family:Bellefair;font-weight:400;font-size:50px;line-height:1.08;margin-top:14px;color:#fff}}
p{{font-size:25px;color:#cfe9e4;margin-top:16px}}
.selos{{display:flex;gap:12px;margin-top:30px}}
.selos span{{background:rgba(255,255,255,.1);border:1.5px solid rgba(227,199,149,.7);border-radius:999px;padding:10px 18px;font-size:21px;font-weight:600;color:#fff}}
.selos b{{color:#E3C795}}
.dir{{position:absolute;right:56px;top:40px;width:420px;height:560px}}
.mold{{position:absolute;right:-16px;top:-14px;width:400px;height:560px;border:3px solid #C9A36A;border-radius:999px 999px 26px 26px}}
.arco{{position:absolute;right:0;top:0;width:400px;height:560px;border-radius:999px 999px 26px 26px;overflow:hidden}}
.arco img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%}}
.bolha{{position:absolute;left:-40px;bottom:-6px;width:170px;height:170px;border-radius:50%;overflow:hidden;border:7px solid #0F3F3B}}
.bolha img{{width:100%;height:100%;object-fit:cover}}
</style></head><body>
<div class="esq">
 {WM}
 <svg class="fio" viewBox="0 0 520 60" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 52 C150 8 360 6 514 40"/><path d="M60 40 C54 32 52 24 54 16M110 28 C106 20 106 12 110 4M170 21 C168 13 170 6 175 0M230 18 C232 10 236 4 242 0M290 19 C294 11 300 6 307 3M350 23 C356 15 363 11 371 9M410 30 C417 23 425 20 434 20M462 37 C470 31 478 29 488 30"/></svg>
 <h1>Lash &amp; brow studio,<br>O'Connell Street, Dublin 1</h1>
 <p>Find your lash style, see the price and book</p>
 <div class="selos"><span><b>5.0</b> · 806 reviews on Fresha</span><span>Irish Awards winner</span></div>
</div>
<div class="dir"><div class="mold"></div><div class="arco"><img src="{IMG}/lounge-letras.jpg"></div><div class="bolha"><img src="{IMG}/r-green.jpg"></div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
tmp.unlink()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
