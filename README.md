# Lashes Gal & Co. · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - Logo: `wordmark()` converte em curvas "LASHES" e "GAL" (Bellefair, GAL engrossado com contorno), "&CO." e "The Beauty Lounge" (Golos Text), a partir de `assets-src/fonts/` (OFL). `MONO_G` é o monograma dourado da GURIA.
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. O Google e o bio.site mostram +353 83 808 8510, que vira `353838088510`; confirmar com a dona.
- Ideias principais:
  - **Lash Finder**: efeito (Classic, Hybrid, YY Volume, Korean Lash Lift), formato (Natural ou Foxy Eyes), situação (set novo, infill com a data do último set e a regra das 3 semanas, extensões de outro salão com remoção), sobrancelha e Lash Bath. O olho em SVG redesenha os fios ao vivo (`estilo()`, `pathFio()`), a sobrancelha muda com a escolha, e o resumo mostra serviço, preço e tempo do Fresha. Dias e horários só dentro do horário de cada dia (`HORARIO`, `Europe/Dublin`) e que cabem o tratamento. Mensagem pronta no WhatsApp (`mensagem()`) e botão para o Fresha.
  - **Lembrete do infill**: data do último set, janela de 2 a 3 semanas e arquivo `.ics` para a agenda do celular.
  - Faixa "hoje" com aberto/fechado e a semana; aviso de Natal até 24/12.
  - Para testar o horário: `?t=HH:MM&d=N` (0 = domingo).
- Preços, serviços, horário e avaliações: Fresha (ver `docs/pesquisa.md`). Lash Bath €18: post de 04/11/2026.
- Fotos (`img/`): portfólio e galeria do Fresha da própria loja, quadros do reel do lounge (20/11/2026) e do reel da Pâmela (19/10/2026), post de 17/11/2026 (`brow-wax.jpg`). Nenhuma criança, nenhum banco de imagem.
