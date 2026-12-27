# Patrulha Estelar — instruções para o Claude

Jogo de nave pixel-art 16 bits para celular (PWA), feito por Miguel com o Claude. Miguel não programa: descreve, testa no celular e devolve impressões. O Claude escreve, testa e publica.

## Onde fica cada coisa
- Jogo inteiro em `index.html` (canvas 2D, sprites desenhados em código). Também: `sw.js` (cache), `manifest.webmanifest`, ícones, `fonts/` (OFL). Letras: Chakra Petch (`--ft`) para o que se lê ou toca nos menus; Jersey 15 (`--fp`) para títulos; dentro do jogo, só a letra de pixels do canvas.
- Retratos dos pilotos em `pilotos.js` (gerado por `python3 dev/corta-pilotos.py` a partir de `dev/pilotos-folha.png`); é a única arte que não é desenhada em código.
- Ferramentas de desenvolvimento em `dev/` (não entram no cache do app).
- Site: https://patrulha-estelar-mbc.pages.dev — Cloudflare Pages, projeto `patrulha-estelar-mbc`, publica sozinho a cada push na `main`.
- Artefato no Claude: slug `e9470617-b473-4670-acfa-d08775d3402c`, atualizado junto.
- Regras do jogo e histórico: documento do projeto "Patrulha Estelar – documento do jogo". Se divergir do código, vale o código.

## A cada mudança
1. `git pull` antes de mexer.
2. Rodar `python3 dev/teste.py` (checa a sintaxe e abre o jogo em celular deitado, 852×393, toque; salva capturas em `/tmp/patrulha/`). Olhar as capturas.
3. Aumentar a versão do cache em `sw.js` (`patrulha-vNN`).
4. Commit em nome de Miguel (`Miguel Conde <miguelbconde@users.noreply.github.com>`), mensagem em português; push na `main`.
5. Conferir o deploy pela API do Cloudflare (`/accounts/{id}/pages/projects/patrulha-estelar-mbc/deployments`).
6. Republicar o artefato.
7. Atualizar o documento do projeto quando uma regra do jogo mudar.

## Como responder
- Português, curto (Miguel lê no celular). Dizer o que mudou no jogo, não no código.
- Números em coisas que se sentem jogando: acertos, segundos.
- No fim, lembrar de fechar e abrir o app para pegar a versão nova.

## Princípios do jogo
- Público: crianças a partir de uns 10 anos e adultos nostálgicos (desde 19/12/2026; antes, pensado para o Mateus, 6 anos). Nomes, humor e música sem cara de jogo infantil. Pixel-art 16 bits refinado.
- Duas línguas: inglês (padrão) e português, com botão na tela inicial. Todo texto novo precisa de versão em inglês: no canvas, a função `text()` traduz pelo dicionário `EN` (chave = texto em português, maiúsculo) e pelas regras `LRULES`; no HTML, usar `tt('pt','en')`.
- Tudo visual: botões grandes, pouco texto, energia só em barras (nada de "-12").
- Tela cheia deitada, controles integrados à tela.
- Desafio de verdade: sem defesa infalível; inimigos não vão embora sozinhos; tiros inimigos não são destruídos pelo laser.
- Monstros e música originais.
- Nunca monetizar dentro do jogo.
