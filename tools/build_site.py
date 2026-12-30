#!/usr/bin/env python3
"""Gera o site estático local a partir dos .md em docs/.
Visual: mesmo do site Atos Conjuntos RFB/CGIBS e do Manual de Emissão de DFe
(creme #F6F1E5, verde-escuro #123D2C, vermelho-tijolo #9B2D23,
Fraunces + Inter, cabeçalho fixo com navegação em pílula).
Uso: python3 tools/build_site.py
Ao publicar no GitHub Pages, preencher SITE com a URL pública final
(para canonical e Open Graph) e rodar o build de novo.
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://silvioalbqrq.github.io/cgsn-simples-nacional/'
ATUALIZADO = '30/12/2026'
FEATURED = {186, 190, 196, 199, 200}  # marcos do ano, card verde na inicial

def inline(s):
    s = html.escape(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.md)\)', lambda m: f'<a href="{m.group(2)[:-3]}.html">{m.group(1)}</a>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.html(?:#[^)\s]*)?)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'(?<!href=")(?<!>)(https?://[^\s<\)]+)', r'<a href="\1">\1</a>', s)
    return s

def md2html(md):
    lines, out, i = md.splitlines(), [], 0
    def close_lists(): pass
    def render_list(items):
        # items: (indent, tag, start, text); nested items follow their parent
        base, tag, start = items[0][0], items[0][1], items[0][2]
        open_tag = f'<ol start="{start}">' if tag == 'ol' and start != 1 else f'<{tag}>'
        parts, j = [open_tag], 0
        while j < len(items):
            if items[j][0] != base: j += 1; continue
            parts.append(f'<li>{inline(items[j][3])}'); j += 1
            child = []
            while j < len(items) and items[j][0] > base:
                child.append(items[j]); j += 1
            if child: parts.append(render_list(child))
            parts.append('</li>')
        parts.append(f'</{tag}>')
        return ''.join(parts)
    def list_item(ln):
        m = re.match(r'^(\s*)[-*]\s+(.*)', ln)
        if m: return (len(m.group(1)), 'ul', 1, m.group(2))
        m = re.match(r'^(\s*)(\d+)[.)]\s+(.*)', ln)
        return (len(m.group(1)), 'ol', int(m.group(2)), m.group(3)) if m else None
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            close_lists(); buf = []; i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                buf.append(lines[i]); i += 1
            out.append('<pre><code>' + html.escape('\n'.join(buf)) + '</code></pre>'); i += 1; continue
        if re.match(r'^\|.*\|\s*$', ln) and i + 1 < len(lines) and re.match(r'^\|[\s:\-\|]+\|\s*$', lines[i+1]):
            close_lists()
            head = [c.strip() for c in ln.strip().strip('|').split('|')]
            out.append('<div class="table-card" tabindex="0"><table><thead><tr>' +
                       ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>')
            i += 2
            while i < len(lines) and re.match(r'^\|.*\|\s*$', lines[i]):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                out.append('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>'); i += 1
            out.append('</tbody></table></div>'); continue
        m = re.match(r'^(#{1,4})\s+(.*)', ln)
        if m:
            close_lists(); lvl = len(m.group(1))
            out.append(f'<h{lvl}>{inline(m.group(2))}</h{lvl}>'); i += 1; continue
        if re.match(r'^\s*---+\s*$', ln):
            close_lists(); out.append('<hr>'); i += 1; continue
        if ln.startswith('> '):
            close_lists(); buf = []
            while i < len(lines) and lines[i].startswith('>'):
                buf.append(lines[i][2:] if lines[i].startswith('> ') else lines[i][1:]); i += 1
            out.append('<blockquote>' + md2html('\n'.join(buf)) + '</blockquote>'); continue
        if list_item(ln):
            items = []
            while i < len(lines) and (x := list_item(lines[i])):
                items.append(x); i += 1
            out.append(render_list(items)); continue
        if not ln.strip():
            close_lists(); i += 1; continue
        close_lists(); buf = [ln.strip()]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,4}\s|[-*]\s|\d+[.)]\s|>\s|\||```)', lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append(f'<p>{inline(" ".join(buf))}</p>')
    close_lists()
    return '\n'.join(out)

LOGO = ('<span class="logo"><svg aria-hidden="true" focusable="false" width="27" height="27" viewBox="0 0 64 64">'
        '<text x="28" y="48" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" font-size="42" font-weight="700" fill="#F6F1E5">§</text>'
        '<circle cx="48" cy="44" r="4.4" fill="#C0392B"/></svg></span>')

def header(prefix, active):
    def cls(k): return ' class="active" aria-current="page"' if k == active else ''
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{prefix}index.html">{LOGO}<span>
<small>CGSN · Simples Nacional</small>
<strong>Resoluções CGSN de 2026</strong></span></a>
<nav class="pills" aria-label="Principal">
<a href="{prefix}index.html"{cls('inicio')}>Início</a>
<a href="{prefix}index.html#resolucoes"{cls('resolucoes')}>Resoluções</a>
<a href="{prefix}linha-do-tempo.html"{cls('linha')}>Linha do tempo</a>
<a href="{prefix}glossario.html"{cls('glossario')}>Glossário</a>
<a href="{prefix}fontes.html"{cls('fontes')}>Fontes</a>
</nav></div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
<div class="fname">Resoluções CGSN de 2026</div>
<div class="ftag">Simples Nacional · IBS · CBS</div>
<nav aria-label="Rodapé">
<a href="{prefix}index.html#resolucoes">Resoluções</a>
<a href="{prefix}linha-do-tempo.html">Linha do tempo</a>
<a href="{prefix}glossario.html">Glossário</a>
<a href="{prefix}fontes.html">Fontes</a>
<a href="https://silvioalbqrq.github.io/ato-rfb-cgibs/">Atos Conjuntos RFB/CGIBS</a>
<a href="https://silvioalbqrq.github.io/manual-emissao-dfe/">Manual de Emissão de DFe</a>
</nav>
<div class="fine">Análise didática para estudo — conteúdo informativo, não substitui o texto oficial publicado no DOU. Atualizado em {ATUALIZADO}.</div>
</div></footer>'''

def page(title, body, prefix='', active='inicio', desc=None, path=''):
    if not desc:
        desc = 'Análise didática e detalhada das Resoluções do Comitê Gestor do Simples Nacional (CGSN) de 2026, da nº 185 à nº 200, para estudo e leitura posterior.'
    desc = desc[:160].rsplit(' ', 1)[0] if len(desc) > 160 else desc
    t, d = html.escape(title), html.escape(desc)
    seo = ''
    if SITE:
        url = SITE + path
        seo = f'''
<link rel="canonical" href="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="pt_BR">
<meta property="og:image" content="{SITE}assets/icon-512.png">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}assets/icon-512.png">'''
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}"><meta name="theme-color" content="#123D2C">{seo}
<link rel="icon" href="{prefix}assets/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/style.css?v={re.sub(r'[^0-9]', '', ATUALIZADO)}">
</head><body>
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
{header(prefix, active)}
<main class="wrap" id="conteudo" tabindex="-1">{body}</main>
{footer(prefix)}
</body></html>'''

def meta(md, path):
    title = re.search(r'^#\s+(.*)', md, re.M).group(1).strip()
    short = title.split('—', 1)[1].strip() if '—' in title else title
    num = re.search(r'nº\s*(\d+)', title)
    ementa = ''
    m = re.search(r'\|\s*Ementa[^|]*\|\s*([^|]+)\|', md)
    if m: ementa = re.sub(r'\*\*', '', m.group(1)).strip().strip('"“”')
    if not ementa:
        m = re.search(r'## 1\. Em linguagem simples\s*\n+(?:[-*]\s*)?(.+)', md)
        if m: ementa = re.sub(r'\*\*', '', m.group(1)).strip()
    if len(ementa) > 200: ementa = ementa[:197].rsplit(' ', 1)[0] + '…'
    data = ''
    m = re.search(r'\|\s*Número[^|]*\|\s*([^|]+)\|', md)
    if m: data = re.sub(r'\*\*', '', m.group(1)).strip()
    return dict(title=title, short=short, num=int(num.group(1)) if num else 999,
                ementa=ementa, data=data, stem=path.stem)

def collect(sub):
    items = []
    for p in sorted((ROOT / 'docs' / sub).glob('*.md')):
        md = p.read_text(encoding='utf-8')
        it = meta(md, p); it['md'] = md; it['sub'] = sub
        items.append(it)
    return sorted(items, key=lambda x: (x['num'], x['stem']))

def official_link(it):
    m = re.search(r'##\s*9\. Fontes oficiais(.*)', it['md'], re.S)
    urls = [u.rstrip(').,;') for u in re.findall(r'https?://[^\s)\]]+', m.group(1) if m else it['md'])]
    direto = next((u for u in urls if any(k in u for k in ('in.gov.br', 'normas.receita'))), None)
    url = direto or (urls[0] if urls else '')
    if not url:
        return ''
    rotulo = 'Texto oficial da resolução' if direto else 'Página oficial sobre a resolução'
    return f'<p class="ato-link"><strong>{rotulo}:</strong> <a href="{html.escape(url, quote=True)}">{html.escape(url)}</a></p>'

def build_pages(items):
    for idx, it in enumerate(items):
        prev = items[idx-1] if idx > 0 else None
        nxt = items[idx+1] if idx + 1 < len(items) else None
        pager = '<div class="pager">'
        pager += f'<a href="{prev["stem"]}.html">← Nº {prev["num"]} · {html.escape(prev["short"][:50])}</a>' if prev else '<span></span>'
        pager += f'<a href="{nxt["stem"]}.html">Nº {nxt["num"]} · {html.escape(nxt["short"][:50])} →</a>' if nxt else '<span></span>'
        pager += '</div>'
        body = (f'<div class="crumb"><a href="../index.html">Início</a> · Resoluções CGSN de 2026</div>'
                f'<article class="article">{md2html(it["md"])}</article>' + official_link(it) + pager)
        out = ROOT / it['sub'] / f'{it["stem"]}.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(it['title'], body, prefix='../', active='resolucoes',
                            desc=f"{it['title']} — {it['ementa']}",
                            path=f"{it['sub']}/{it['stem']}.html"), encoding='utf-8')

def cards(items):
    out = []
    for it in items:
        cls = 'card featured' if it['num'] in FEATURED else 'card'
        extra = ' roteiro prático pgdas-d gov.br regime de caixa folha fs12 defis' if it['num'] == 196 else ''
        out.append(f'''<a class="{cls}" id="res-{it['num']}" href="{it['sub']}/{it['stem']}.html" data-search="{html.escape((it['title']+' '+it['ementa']+extra).lower())}">
<div class="num">{it['num']}</div><h3>{html.escape(it['short'])}</h3>
<p>{html.escape(it['ementa'])}</p>
<div class="meta">{html.escape(it['data'])}</div>
<div class="open">Abrir análise →</div></a>''')
    return '\n'.join(out)

def main():
    resolucoes = collect('resolucoes')
    build_pages(resolucoes)
    for extra, active in [('fontes', 'fontes'), ('glossario', 'glossario'), ('linha-do-tempo', 'linha')]:
        p = ROOT / 'docs' / f'{extra}.md'
        if p.exists():
            md = p.read_text(encoding='utf-8')
            t = re.search(r'^#\s+(.*)', md, re.M).group(1)
            body = f'<article class="article">{md2html(md)}</article>'
            (ROOT / f'{extra}.html').write_text(
                page(t, body, active=active, desc=f'{t} — Resoluções CGSN de 2026 (Simples Nacional).',
                     path=f'{extra}.html'), encoding='utf-8')
    primeira = resolucoes[0]['num'] if resolucoes else 0
    ultima = resolucoes[-1]['num'] if resolucoes else 0
    body = f'''
<div class="hero"><div>
<p class="eyebrow">Para estudo · Atualizado em {ATUALIZADO}</p>
<h1>Resoluções CGSN de 2026, da nº {primeira} à nº {ultima}</h1>
<p class="lead">Análise didática e detalhada de cada resolução do Comitê Gestor
do Simples Nacional publicada em 2026 — o que a norma determina, quem é afetado,
vigência e produção de efeitos, o que ela <strong>não</strong> muda e o efeito
para a empresa do Simples. Sem inventar: texto da norma, interpretação e lacuna
vêm separados.</p>
<div class="seals"><span class="seal">✓ Fonte oficial DOU / Receita Federal</span>
<span class="seal">▦ Série contínua, sem lacuna de numeração</span>
<span class="seal">◷ Cobrança CBS/IBS: 01/03/2027</span></div>
</div>
<aside class="panel"><h2>Regra de leitura</h2>
<p>A série de 2026 começa na <strong class="hl">nº 185</strong> —
a nº 184 é de novembro de 2025 — e, até {ATUALIZADO}, a última localizada é a
<strong class="hl">nº {ultima}</strong>. Várias resoluções escrevem
efeitos a partir de 01/01/2027; pelo Comunicado Conjunto RFB/CGIBS de 23/12/2026,
a cobrança de CBS e IBS começa em <strong class="hl">01/03/2027</strong>,
com destaque apenas em teste até 28/02/2027 e exceção expressa do Simples puro.
E a <strong class="hl">Resolução CGSN nº 200/2026</strong>, de 28/12/2026
(DOU extra de 29/12/2026), suspendeu de 01/01 a 28/02/2027 os dispositivos das
nº 186, 190, 196 e 199 ligados ao IBS/CBS: no bimestre vale a tributação de
31/12/2026, inclusive os Anexos I a V da Resolução nº 140/2018 — o DAS de
janeiro e fevereiro de 2027 está resolvido. O fim do regime de caixa não foi
suspenso.</p>
<div class="stats">
<div><b>{len(resolucoes)}</b><span>Resoluções analisadas</span></div>
<div><b>{primeira}</b><span>Primeira de 2026</span></div>
<div><b>{ultima}</b><span>Última até {ATUALIZADO}</span></div>
</div></aside></div>

<section id="resolucoes">
<p class="sec-eyebrow">Comitê Gestor do Simples Nacional</p>
<h2 class="sec">Resoluções CGSN de 2026</h2>
<p class="sec-sub">Em ordem de numeração: prorrogações por calamidade, opção pelo
Simples e pelo regime regular de IBS/CBS para 2027, NFS-e nacional, a incorporação
do IBS e da CBS ao regulamento (Resolução CGSN nº 140/2018), arrecadação e partilha,
MEI de 2027, regimento interno, notas técnicas e a suspensão de janeiro e
fevereiro de 2027 (nº 200). Os cards em verde são os marcos
do ano. Busque por número, tema ou palavra da ementa.</p>
<search class="search"><label for="busca" class="visually-hidden">Buscar nas resoluções</label><input id="busca" type="search" aria-describedby="busca-resultado" placeholder="Buscar por número, tema ou palavra da ementa… (ex.: 200, suspensão, MEI, NFS-e, opção, caixa, calamidade)"></search><p id="busca-resultado" class="search-count" role="status" aria-live="polite"></p>
<div class="grid" id="grid-resolucoes">{cards(resolucoes)}</div>
</section>

<section><div class="band">
<p class="sec-eyebrow">Antes de aplicar qualquer prazo de 2027</p>
<h2>O relógio mudou: cobrança só em 01/03/2027</h2>
<p>O acordo homologado no STF em 21/12/2026 e o Comunicado Conjunto RFB/CGIBS de
23/12/2026 mantiveram os tributos atuais até 28/02/2027, com destaque de CBS/IBS
apenas em teste nesse período e exceção expressa para o Simples puro. As
resoluções deste site que falam em efeitos de 01/01/2027 foram escritas antes
desse marco: cada página traz o alerta onde isso importa. E a Resolução CGSN
nº 200/2026 suspendeu, de 01/01 a 28/02/2027, os dispositivos das nº 186, 190,
196 e 199 ligados ao IBS/CBS — DAS do bimestre com a tributação de 31/12/2026.
Veja a
<a href="linha-do-tempo.html">linha do tempo</a> e as
<a href="fontes.html">fontes oficiais</a>.</p>
</div></section>
<script>
const q=document.getElementById('busca'), out=document.getElementById('busca-resultado');
const norm=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();
q.addEventListener('input',()=>{{const t=norm(q.value.trim());let n=0;
document.querySelectorAll('[data-search]').forEach(c=>{{
const ok=!t||norm(c.dataset.search).includes(t);c.style.display=ok?'':'none';if(ok)n++;}});
out.textContent=t?`${{n}} ${{n===1?'resultado encontrado':'resultados encontrados'}}`:'';}});
</script>'''
    (ROOT / 'index.html').write_text(
        page('Resoluções CGSN de 2026 — Simples Nacional', body, active='inicio'), encoding='utf-8')
    if SITE:
        paths = ['index.html'] + [f'{e}.html' for e in ('linha-do-tempo', 'glossario', 'fontes') if (ROOT / f'{e}.html').exists()] \
            + [f"resolucoes/{it['stem']}.html" for it in resolucoes]
        urls = ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in paths)
        (ROOT / 'sitemap.xml').write_text(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>',
            encoding='utf-8')
    print(f'OK: {len(resolucoes)} resoluções ({primeira} a {ultima}) -> index.html')

if __name__ == '__main__':
    main()
