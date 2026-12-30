# Resoluções CGSN de 2026 — análise didática

Site de estudo, no mesmo visual do
[site dos Atos Conjuntos RFB/CGIBS](https://silvioalbqrq.github.io/ato-rfb-cgibs/)
e do [Manual de Emissão de DFe](https://silvioalbqrq.github.io/manual-emissao-dfe/),
com análise didática e detalhada, para leitura posterior, de **todas as
Resoluções do Comitê Gestor do Simples Nacional (CGSN) de 2026** até
30/12/2026: da **nº 185**, de 09/03/2026, à **nº 200**, de 28/12/2026
(DOU extra de 29/12/2026) — 16 resoluções, série contínua, sem lacuna de
numeração. A nº 184 é de novembro de 2025.

Cada página traz ficha da resolução (número, DOU, ementa literal, normas
alteradas/revogadas), explicação em linguagem simples, detalhamento artigo a
artigo ou por blocos, quem é afetado, vigência e prazos, o que a norma
**não** muda, relação com outras normas, checklist de estudo, efeito para
empresa do Simples Nacional e fontes oficiais. Sem inventar: texto da norma,
interpretação e lacuna vêm separados.

Em 27/12/2026, a página da Resolução CGSN nº 196/2026 ganhou roteiro
prático em uma página, exemplos ilustrativos, providências por bloco e
checklist por momento, com leitura conjunta da Resolução nº 199/2026
(gov.br a partir de 05/04/2027, art. 45-B e tabelas substituídas) e ponto
relacionado do Portal do Simples Nacional sobre FS12 em novembro e
dezembro/2026, identificado como fora do texto da nº 196.

> Marco de leitura: pelo acordo homologado no STF em 21/12/2026 e pelo
> Comunicado Conjunto RFB/CGIBS de 23/12/2026, a cobrança de CBS, IBS e
> Imposto Seletivo começa em **01/03/2027**, com destaque apenas em teste até
> 28/02/2027 e exceção expressa do Simples puro. Efeitos de 01/01/2027
> escritos nas resoluções devem ser relidos com esse marco. Em 30/12/2026, a
> Resolução CGSN nº 200/2026 entrou no site: ela suspende de 01/01 a
> 28/02/2027 os dispositivos das nº 186, 190, 196 e 199 ligados ao IBS/CBS,
> e o DAS de janeiro e fevereiro de 2027 segue a tributação de 31/12/2026.

## Como abrir localmente

Abra `index.html` no navegador. Para regenerar as páginas a partir dos textos
em `docs/`:

```bash
python3 tools/build_site.py
```

## Estrutura

- `index.html` — página inicial, com busca e cards das 16 resoluções.
- `resolucoes/` — páginas geradas de cada resolução.
- `docs/resolucoes/` — textos-fonte em Markdown; `docs/linha-do-tempo.md`,
  `docs/glossario.md` e `docs/fontes.md` — páginas de apoio.
- `linha-do-tempo.html`, `glossario.html`, `fontes.html` — páginas de apoio.
- `assets/css/style.css` — visual (creme `#F6F1E5`, verde-escuro `#123D2C`,
  vermelho-tijolo `#9B2D23`, Fraunces + Inter), o mesmo do site dos Atos
  Conjuntos RFB/CGIBS.
- `assets/icon.svg` / `assets/favicon.svg` / `favicon.ico` /
  `apple-touch-icon.png` / `icon-256.png` / `icon-512.png` — ícone próprio
  deste site (diferente dos sites irmãos): selo jurídico “§” serifado creme
  com selo vermelho sobre verde `#123D2C`, sem referência ao ano; “CGSN”
  dourado só no ícone grande.
- `.nojekyll` — o site é HTML estático, pronto para GitHub Pages sem Jekyll.

## Publicação

Publicado em 24/12/2026 em
https://silvioalbqrq.github.io/cgsn-simples-nacional/ (GitHub Pages, branch
`main`, raiz). `SITE` em `tools/build_site.py` já está preenchido com essa
URL — canonical, Open Graph, `twitter:card` e `sitemap.xml` saem do build.
Para atualizar: editar os `.md` em `docs/`, rodar `python3 tools/build_site.py`,
commitar e dar push.

## Licença

Texto sob Creative Commons Atribuição 4.0 Internacional (CC BY 4.0) — ver
[LICENSE](LICENSE). Textos de normas oficiais citados seguem o regime próprio
dos atos normativos.

## Ressalvas

- Conteúdo informativo, atualizado em 30/12/2026. Não substitui o texto
  oficial do DOU, a análise do contador nem a orientação da administração
  tributária.
- As tabelas completas de alíquotas e partilha dos anexos da Resolução CGSN
  nº 140/2018 (alteradas pelas nº 190, 196 e 199) devem ser conferidas no
  texto oficial linkado em cada página; as análises registram quais anexos
  mudam e os períodos de vigência.
- Lacunas e divergências de fonte estão registradas nas próprias páginas.
