"""Testa a pilotagem com dedos de verdade (CDP), inclusive quando o aparelho "esquece" de avisar que um dedo saiu.
Uso: python3 dev/teste-dedos.py [pasta do jogo]"""
import os, subprocess, sys
from playwright.sync_api import sync_playwright
RAIZ = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('/tmp/patrulha', exist_ok=True)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8766'], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
falhas = 0
def ok(nome, v, info=''):
    global falhas
    falhas += not v
    print('ok   ' if v else 'FALHA', nome, info)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(viewport={'width': 852, 'height': 393}, has_touch=True, is_mobile=True)
        pg = c.new_page(); erros = []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        # engole avisos de dedo solto: 1 = só pointerup; 2 = todos
        pg.add_init_script("window.engole=0;for(const ev of['pointerup','pointercancel','touchend','touchcancel','lostpointercapture'])addEventListener(ev,e=>{if(engole===2||engole===1&&ev[0]!=='t')e.stopImmediatePropagation()},true)")
        pg.goto('http://localhost:8766/'); pg.wait_for_timeout(1200)
        cdp = c.new_cdp_session(pg)
        def t(tipo, *ds): cdp.send('Input.dispatchTouchEvent', {'type': tipo, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, x, y in ds]})
        def solta_um(i, x, y): cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': [{'x': x, 'y': y, 'id': i}]})  # a lista é a dos dedos que saem
        def x(): return pg.evaluate('p.x')
        def espera(ms): pg.wait_for_timeout(ms)
        def novo(chefe=False):
            pg.evaluate("engole=0;store.set('pe_tut',1);hideOv();startFase(1);setState('travel');setUI();p.x=p.tx=p.y=p.ty=0;drag=null;aimTouch=null")
            if chefe: pg.evaluate("objs=[];startDuel(false)")
            pg.evaluate("window.__v&&clearInterval(__v);window.__v=setInterval(()=>{p.hp=p.maxhp||p.hp},50)"); espera(300)
        def arrasta(i, x0, y0, dx, dy, outros=()):
            t('touchStart', *outros, (i, x0, y0))
            for k in range(1, 9): t('touchMove', *outros, (i, x0 + dx*k/8, y0 + dy*k/8)); espera(16)
        for chefe in (False, True):
            n = 'chefe: ' if chefe else 'viagem: '
            novo(chefe); arrasta(1, 170, 280, -80, 40); espera(1500); a = x()
            ok(n+'segurar leva ao canto', a < -0.6, f'{a:.2f}')
            t('touchEnd'); espera(150); ok(n+'soltar solta a nave', pg.evaluate('drag===null'))
            arrasta(1, 150, 280, 100, 0); espera(500); ok(n+'volta do canto', x() > a+0.2, f'{x():.2f}'); t('touchEnd')
            for modo in (1, 2):
                novo(chefe); arrasta(1, 170, 280, -80, 40); espera(1500); pg.evaluate(f'engole={modo}'); t('touchEnd'); espera(100); pg.evaluate('engole=0')
                a = x(); arrasta(1, 150, 280, 100, 0); espera(500)
                ok(n+f'dedo esquecido ({modo}): dedo novo tira do canto', x() > a+0.2, f'{a:.2f} -> {x():.2f}')
                if modo == 2 and chefe: pg.screenshot(path='/tmp/patrulha/dedos.png')
                t('touchEnd')
        # atirar com o outro dedo não pode soltar a nave
        novo(); arrasta(1, 170, 280, 60, 0)
        f = pg.evaluate("(()=>{const r=fireB.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()")
        t('touchStart', (1, 230, 280), (2, *f)); espera(200)
        ok('dois dedos: pilota e atira', pg.evaluate('!!drag&&tfire'))
        a = x(); arr = [(1, 230-10*k, 280) for k in range(1, 9)]
        for d in arr: t('touchMove', d, (2, *f)); espera(16)
        espera(300); ok('dois dedos: nave obedece', x() < a-0.1); solta_um(2, *f); espera(100)
        ok('soltar o tiro mantém a nave', pg.evaluate('!!drag&&!tfire'))
        # esbarrão de outro dedo na esquerda: ao sair, o primeiro retoma
        t('touchStart', (1, 150, 280), (3, 300, 200)); espera(80); solta_um(3, 300, 200); espera(80)
        a = x()
        for k in range(1, 9): t('touchMove', (1, 150+12*k, 280)); espera(16)
        espera(400); ok('depois de um esbarrão, o dedão retoma', x() > a+0.1, f'{a:.2f} -> {x():.2f}'); t('touchEnd')
        ok('sem erros', not erros, str(erros)); b.close()
finally: srv.terminate()
sys.exit(1 if falhas else 0)
