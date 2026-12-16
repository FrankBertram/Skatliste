# Handy-Screenshot (Querformat) für die Landingpage – nicht hochladen.
# Vorher Dev-Server "skatliste" (Port 8792) starten, dann: python -I landing/_screenshot_handy.py
import sys; sys.stdout.reconfigure(encoding="utf-8")
from playwright.sync_api import sync_playwright
OUT = "C:/Skat_Spieltag/4erListe/landing/"
AUFR = """() => { const t=document.getElementById('test-mode-badge'); if(t) t.remove();
  document.querySelectorAll('body *').forEach(e=>{ if(e.children.length===0 && /© 2026/.test(e.textContent)) e.style.visibility='hidden'; });
  const u=[...document.querySelectorAll('button')].find(x=>/Änderung übernehmen/.test(x.textContent) && x.offsetParent); if(u) u.click(); }"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={'width': 844, 'height': 390}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.goto("http://localhost:8792/landing/_demo_setup.html")
    pg.wait_for_timeout(4000)
    pg.evaluate(AUFR); pg.wait_for_timeout(800)
    pg.evaluate("() => { const d=document.querySelector('dialog[open]'); if(d) d.close(); window.scrollTo(0,0); }")
    pg.wait_for_timeout(500)
    print(pg.evaluate("() => [document.body.className, document.querySelector('dialog[open]')?.id]"))
    pg.screenshot(path=OUT+"handy.png")
    b.close()
print('ok')
