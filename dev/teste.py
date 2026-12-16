"""Teste rápido do Patrulha Estelar.

Uso: python3 dev/teste.py [url]
Sem url, testa o index.html local. Checa a sintaxe do JavaScript, abre o jogo
como celular deitado (852x393, toque), toca em Jogar e salva capturas em /tmp/patrulha/.
"""
import os, re, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = '/tmp/patrulha'
os.makedirs(SAIDA, exist_ok=True)

# 1. Sintaxe
html = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.S)
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f:
    f.write('\n;\n'.join(scripts))
r = subprocess.run(['node', '--check', f.name], capture_output=True, text=True)
if r.returncode:
    print('ERRO DE SINTAXE:\n' + r.stderr)
    sys.exit(1)
print('sintaxe ok')

# 2. Abrir o jogo
url = sys.argv[1] if len(sys.argv) > 1 else None
servidor = None
if not url:
    servidor = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=RAIZ,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = 'http://localhost:8765/'
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        c = b.new_context(viewport={'width': 852, 'height': 393}, has_touch=True,
                          is_mobile=True, device_scale_factor=2)
        pg = c.new_page()
        erros = []
        pg.on('pageerror', lambda e: erros.append(str(e)))
        pg.on('console', lambda m: m.type == 'error' and erros.append(m.text))
        pg.goto(url)
        pg.wait_for_timeout(2500)
        pg.screenshot(path=f'{SAIDA}/1-abertura.png')
        pg.touchscreen.tap(426, 277)  # botão Jogar
        pg.wait_for_timeout(2000)
        pg.screenshot(path=f'{SAIDA}/2-depois-de-jogar.png')
        b.close()
    print('erros:', erros or 'nenhum')
    print('capturas em', SAIDA)
    sys.exit(1 if erros else 0)
finally:
    if servidor:
        servidor.terminate()
