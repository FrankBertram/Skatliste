from playwright.sync_api import sync_playwright
OUT = "C:/Skat_Spieltag/4erListe/landing/"
AUFR = """() => { const t=document.getElementById('test-mode-badge'); if(t) t.remove();
  document.querySelectorAll('body *').forEach(e=>{ if(e.children.length===0 && /© 2026/.test(e.textContent)) e.style.visibility='hidden'; });
  const u=[...document.querySelectorAll('button')].find(x=>/Änderung übernehmen/.test(x.textContent) && x.offsetParent); if(u) u.click(); }"""
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={'width': 1280, 'height': 800}, device_scale_factor=2)
    pg = ctx.new_page()
    pg.goto("http://localhost:8792/landing/_demo_setup.html")
    pg.wait_for_timeout(4000)
    pg.evaluate(AUFR); pg.wait_for_timeout(800)
    tb = pg.evaluate("() => { const r=document.getElementById('skat-table').getBoundingClientRect(); const bs=[...document.querySelectorAll('button')].filter(x=>x.offsetParent && x.getBoundingClientRect().top<300).map(x=>x.getBoundingClientRect().right); return {r:Math.max(r.right,...bs), b:Math.min(r.bottom,800)}; }")
    breite = min(1280, int(tb['r']) + 14)
    pg.screenshot(path=OUT+"beispielliste.png", clip={'x':0,'y':0,'width':breite,'height':int(tb['b'])+8})
    # Abrechnung unten
    pg.set_viewport_size({"width":1180,"height":2200}); pg.wait_for_timeout(800)

    pos = pg.evaluate("""() => { const f=[...document.querySelectorAll('#skat-table td, #skat-table th')].find(c=>/Spielpunkte/.test(c.textContent));
      const t=document.getElementById('skat-table').getBoundingClientRect(); const r=f.getBoundingClientRect(); return {y:r.top-6, b:t.bottom+6, rr:t.right}; }""")
    print(pos, tb)
    pg.screenshot(path=OUT+"abrechnung.png", clip={'x':0,'y':max(0,pos['y']),'width':int(pos['rr'])+14,'height':pos['b']-max(0,pos['y'])})
    # Eingabedialog
    pg.set_viewport_size({"width":1180,"height":820}); pg.wait_for_timeout(800)
    pg.evaluate("() => window.scrollTo(0,0)")
    pg.evaluate("() => { const b=[...document.querySelectorAll('button')].find(x=>/neuer Spieleintrag/.test(x.textContent)); if(b){ b.click(); } }")
    pg.wait_for_timeout(1000)
    pg.evaluate("""() => { const d=document.getElementById('spiel-dialog'); const k=[...d.querySelectorAll('button')];
      const s=k.find(x=>/Wagner/.test(x.textContent)); if(s) s.click(); }""")
    pg.wait_for_timeout(400)
    pg.evaluate("""() => { const d=document.getElementById('spiel-dialog'); const g=[...d.querySelectorAll('button')].find(x=>x.textContent.trim()==='Grand'); if(g) g.click(); }""")
    pg.wait_for_timeout(600)
    d = pg.evaluate("() => { const r=document.getElementById('spiel-dialog').getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; }")
    pg.screenshot(path=OUT+"eingabe.png", clip={'x':max(0,d['x']),'y':max(0,d['y']),'width':d['w'],'height':d['h']})
    b.close()
print('ok')
