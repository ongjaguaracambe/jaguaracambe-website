#!/usr/bin/env python3
# Gera as páginas estáticas do site Jaguaracambé + manifesto de imagens + guia.
import os, re, json, html as _html

OUT = os.environ.get("JACB_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_ERR = 'onerror="__imgErr(this)" onload="__imgOk(this)"'

SITE = "https://jaguaracambe.org/"
def hreflang(fname):
    f = "" if fname == "index.html" else fname
    out = [f'<link rel="alternate" hreflang="pt-BR" href="{SITE}{f}">']
    for l in ("en", "es", "it"):
        out.append(f'<link rel="alternate" hreflang="{l}" href="{SITE}{l}/{f}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{f}">')
    return "\n".join(out)

def esc(s):
    return _html.escape(s, quote=True)

# ---------------------------------------------------------------- imagens
SLOTS = {}
CUR = {"page": ""}

def reg(path, label, size, optional=False, ext="jpg"):
    if path not in SLOTS:
        SLOTS[path] = dict(path=path, label=label, size=size, optional=optional, ext=ext, page=CUR["page"])

def img(path, alt, label, size="", ext="jpg", optional=False, zoom=False, cls="", loading="lazy",
        text_fallback=False, extra="", keep=False):
    reg(path, label, size, optional, ext)
    a = [f'src="assets/img/{path}.{ext}"', f'alt="{esc(alt)}"']
    if cls: a.append(f'class="{cls}"')
    if loading: a.append(f'loading="{loading}"')
    a.append('decoding="async"')
    if optional: a.append("data-optional")
    if zoom: a.append("data-zoom")
    if text_fallback: a.append("data-text-fallback")
    if keep: a.append("data-keep")
    if extra: a.append(extra)
    a.append(IMG_ERR)
    return "<img " + " ".join(a) + ">"

def media(path, alt, label, size="", ext="jpg", cls="", ratio=None, zoom=False, natural=False,
          optional=False, loading="lazy"):
    c = ["media"]
    if ratio and not natural: c.append("media--ratio")
    if natural: c.append("media--natural")
    if cls: c.append(cls)
    st = f' style="--ratio:{ratio}"' if ratio else ""
    z = " data-zoomable" if zoom else ""
    return (f'<div class="{" ".join(c)}"{st}{z}>' +
            img(path, alt, label, size, ext, optional, zoom, loading=loading) + "</div>")

def bg(path, label, size="1600 px de largura (JPG leve)"):
    return img(path, "", label, size, optional=True, cls="bg", loading="lazy")

# ---------------------------------------------------------------- página base
def page(fname, title, desc, key, body):
    doc = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#4e933b">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="{SITE}{'' if fname=='index.html' else fname}">
<link rel="canonical" href="{SITE}{'' if fname=='index.html' else fname}">
{hreflang(fname)}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<link rel="icon" href="assets/img/marca/favicon.png">
<link rel="preconnect" href="https://use.typekit.net" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script>window.__imgq=[];function __imgErr(i){{__imgq.push(["e",i])}}function __imgOk(i){{__imgq.push(["k",i])}}</script>
<link rel="stylesheet" href="https://use.typekit.net/jew7grm.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="css/style.css">
<script src="js/layout.js" defer></script>
<script src="js/site.js" defer></script>
</head>
<body data-page="{key}">
<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<div id="site-top"></div>
<main id="conteudo">
{body}
</main>
<div id="site-footer"></div>
<noscript>
<p style="padding:1rem;text-align:center;font-family:sans-serif">
<a href="index.html">Início</a> · <a href="educacao-ambiental.html">Educação Ambiental</a> · <a href="sou-eu-pequi.html">Sou eu, Pequi</a> ·
<a href="avaliacao-sanitaria.html">Avaliação Sanitária</a> · <a href="monitoramento.html">Monitoramento</a> ·
<a href="canideos.html">Canídeos</a> · <a href="felideos.html">Felídeos</a> · <a href="mefitideos.html">Mefitídeos</a> ·
<a href="mustelideos.html">Mustelídeos</a> · <a href="procionideos.html">Procionídeos</a></p>
</noscript>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)

def paras(lst):
    return "\n".join(f"<p>{p}</p>" for p in lst)

# ================================================================ HOME
CUR["page"] = "Início"
def home():
    CUR["page"] = "Início"
    hero_logo = img("marca/logo-nome-branco", "Jaguaracambé", "Logo só com o nome, branco (banner da página inicial)",
                    "SVG ou PNG transparente, 1400 px de largura", ext="svg", cls="hero__logo",
                    loading="eager", text_fallback=True)
    hero = f'''<section class="hero" aria-labelledby="hero-t">
  <picture class="hero__pic"><source media="(max-width: 700px)" srcset="assets/img/home/hero-mobile.jpg">{img("home/hero", "", "Foto grande do topo da página inicial (computador: 1279 x 524 px; no celular usa home/hero-mobile.jpg, 449 x 423 px)", "2400 px de largura", optional=True, cls="bg", loading="eager", extra='fetchpriority="high"')}</picture>
  <div class="hero__inner">
    <h1 class="vh" id="hero-t">Jaguaracambé — Associação para Conservação da Biodiversidade</h1>
    {hero_logo}
    <p class="hero__tag">Pesquisa e educação <strong>unidas pela conservação</strong></p>
    <div class="btn-row btn-row--center">
      <a class="btn btn--yellow" href="#quem-somos">Conheça a JACB</a>
      <a class="btn btn--outline" href="#apoie">Apoie</a>
    </div>
  </div>
</section>'''

    quem = f'''<section class="section" id="quem-somos">
  <div class="container split">
    <div class="split__text reveal">
      <h2 class="title-xl">Quem somos</h2>
      <p class="lead copy">A Jaguaracambé é uma associação não governamental que visa desenvolver e apoiar ações para a conservação da biodiversidade. Nossa equipe é formada por pesquisadores, educadores, comunicadores e um time de voluntários que, juntos, trabalham pela preservação das espécies com o objetivo de contribuir para a manutenção da Saúde Única.</p>
    </div>
    <div class="split__media reveal">{media("home/quem-somos", "Equipe da Jaguaracambé em campo", "Foto da seção Quem somos", "1400 px de largura", ratio="455 / 353")}</div>
  </div>
</section>'''

    ic = {
        "missao": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/></svg>',
        "visao": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
        "valores": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2z"/></svg>',
    }
    pil = [
        ("missao", "Nossa missão", "Desenvolver pesquisas e projetos que tenham como objetivo promover a conservação da biodiversidade."),
        ("visao", "Visão", "Ser reconhecida pelas ações desenvolvidas para a conservação da biodiversidade atuando como fonte de inspiração para transformação de pessoas."),
        ("valores", "Valores", "Respeito à vida; ética; disciplina; transparência; comprometimento; inclusão; empatia; integridade; fundamento científico; didática; consciência ambiental."),
    ]
    deco = {"missao": '<span class="binder" aria-hidden="true"></span>', "visao": '<span class="tape tape--y" aria-hidden="true"></span>', "valores": '<span class="clip" aria-hidden="true"></span>'}
    kind = {"missao": "note", "visao": "orange", "valores": "torn"}
    rot = {"missao": "-1.8deg", "visao": "1.4deg", "valores": "-1deg"}
    cards_html = "\n".join(f'''    <article class="pillar pillar--{kind[k]} reveal" style="--rot:{rot[k]}">
      {deco[k]}<span class="pillar__icon" aria-hidden="true">{ic[k]}</span>
      <div class="pillar__in">
        <h3><mark>{t}</mark></h3>
        <p>{d}</p>
      </div>
    </article>''' for k, t, d in pil)
    values = f'''<section class="values" aria-label="Missão, visão e valores">
  {bg("fundos/missao", "Textura de fundo verde (missão, visão e valores)")}
  <div class="container pillars">
{cards_html}
  </div>
</section>'''

    projs = [
        ("educacao", "Educação Ambiental", "A Jaguaracambé tem como um de seus alicerces a Educação Ambiental, tanto como um projeto sólido aplicável, quanto como uma finalidade maior intrínseca e inserida em todos os nossos projetos. A educação produz conhecimento e este conhecimento nos possibilita entender melhor o nosso mundo, suas complexidades, sua biodiversidade e beleza.", "educacao-ambiental.html", "Foto do projeto Educação Ambiental"),
        ("pequi", "Sou eu, Pequi", "Nós acreditamos neste projeto porque entendemos que a Pequi pode ser uma grande embaixadora da sua espécie e do Cerrado. Novos projetos podem surgir a partir desse trabalho e desejamos que essa história sensibilize muitas pessoas. Precisamos entender que conservação não se faz sozinho e que a nossa biodiversidade precisa de nós!", "sou-eu-pequi.html", "Foto do projeto Sou eu, Pequi"),
        ("avaliacao", "Avaliação Sanitária", "Com o objetivo de contribuir com informações sanitárias, os pesquisadores da Jaguaracambé vêm desenvolvendo projetos de pesquisa e investigação de agentes infecciosos que podem ser encontrados tanto em animais selvagens, quanto domésticos que circulam em unidades de conservação e áreas preservadas.", "avaliacao-sanitaria.html", "Foto do projeto Avaliação Sanitária"),
        ("monitoramento", "Monitoramento", "A Jaguaracambé realiza o monitoramento de fauna com câmeras trap, que registram imagens e vídeos dos animais em seu habitat natural. Essa técnica permite identificar espécies, observar comportamentos e acompanhar a presença da fauna ao longo do tempo, gerando informações essenciais para ações de pesquisa e conservação no Cerrado.", "monitoramento.html", "Foto do projeto Monitoramento"),
    ]
    arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    rows = []
    for k, t, d, href, lbl in projs:
        rows.append(f'''    <article class="pcard reveal">
      <div class="pcard__photo">{media("home/projeto-" + k, "", lbl, "1400 px de largura", ratio="16 / 10")}<h3>{t}</h3></div>
      <div class="pcard__body">
        <p>{d}</p>
        <a class="pcard__link" href="{href}" aria-label="Saiba mais sobre {t}">Saiba mais <span class="pcard__arrow">{arrow}</span></a>
      </div>
    </article>''')
    projects = f'''<section class="projects section" id="projetos">
  {bg("fundos/projetos", "Textura de fundo da seção Projetos")}
  <div class="container">
    <div class="projects__head reveal"><h2 class="title-xl">Projetos<span> da jaguaracambé</span></h2></div>
    <div class="pgrid">
{chr(10).join(rows)}
    </div>
  </div>
</section>'''

    sp = [
        ("canideos", "Canídeos", "Foto do cartão Canídeos", "4 espécies"),
        ("felideos", "Felídeos", "Foto do cartão Felídeos", "6 espécies"),
        ("mefitideos", "Mefitídeos", "Foto do cartão Mefitídeos", "1 espécie"),
        ("mustelideos", "Mustelídeos", "Foto do cartão Mustelídeos", "4 espécies"),
        ("procionideos", "Procionídeos", "Foto do cartão Procionídeos", "2 espécies"),
    ]
    sp_cards = "\n".join(
        f'''    <a class="species-card reveal" href="{k}.html">
      {media("home/especie-" + k, t, lbl, "900 px de largura (vertical, 4:5)", ratio="4 / 5")}
      <span class="species-card__label"><em>{n}</em><strong>{t}</strong></span>
    </a>''' for k, t, lbl, n in sp)
    especies = f'''<section class="species-home" id="especies">
  {bg("fundos/especies", "Textura de fundo da seção Espécies")}
  <div class="container">
    <div class="species-intro">
      <div class="reveal">
        <h2 class="title-xl">Espécies</h2>
        <p class="call">Clique nas categorias abaixo para conhecer as espécies:</p>
      </div>
      <div class="species-intro__text reveal">
        <p>Nosso nome, <b>Jaguaracambé</b>, homenageia o <b>cachorro-do-mato-vinagre</b>, símbolo da força do Cerrado. Uma espécie rara e ameaçada de extinção que representa o nosso compromisso: <strong>proteger a vida que pulsa no bioma.</strong></p>
        <p>Através de pesquisas e monitoramento de campo, buscamos proteger a fauna como um todo. Nosso trabalho abrange diferentes grupos de mamíferos, fortalecendo o equilíbrio do ecossistema.</p>
      </div>
    </div>
    <div class="species-grid">
{sp_cards}
    </div>
  </div>
</section>'''

    # Equipe: preencha nome e cargo aqui. Quem tiver nome aparece sempre (com a inicial se faltar a foto);
    # linhas sem nome só aparecem se existir a foto equipe-NN.jpg.
    TEAM = [
        ("Ana Paula Nunes", "Presidente"),
        ("Ane Beatriz Teixeira", "Diretora de Captação de Recursos"),
        ("Izabelle Thayná Soares", "Diretora de Pesquisa"),
        ("Jéssica Cabral", "Tesoureira"),
        ("Luiz Fernando Martins", "Suplente Geral"),
        ("Marisa Carvalho", "Diretora de Relações Institucionais"),
        ("Rebeca Macedo", "Diretora de Comunicação"),
        ("Wericles Ribeiro", "Diretor de Educação Ambiental"),
        ("Ana Raquel Gomes Faria", "Pesquisadora"),
        ("Antônia Kedna", "Pesquisadora"),
        ("Arthur", "Pesquisador"),
        ("Beatriz Guimarães", "Médica Veterinária"),
        ("Paulo Mattos", "Pesquisador"),
    ]
    def member(i, nome, cargo):
        ini = "".join(w[0] for w in nome.split()[:2]).upper() if nome else "JACB"
        has = bool(nome or cargo)
        im = img(f"home/equipe-{i:02d}", f"Integrante da equipe JACB: {nome}" if nome else f"Integrante da equipe JACB ({i})",
                 f"Foto da equipe nº {i}" + (f" — {nome}" if nome else " (opcional)"), "900 px de largura (vertical, 4:5)",
                 optional=not has, keep=has)
        cap = ""
        if has:
            cap = '<figcaption class="member__cap">' + (f'<span class="member__role">{cargo}</span>' if cargo else "") + (f'<strong class="member__name">{nome}</strong>' if nome else "") + "</figcaption>"
        tape = ("tape--y", "tape--g", "tape--o")[(i - 1) % 3]
        return f'''        <li class="carousel__item" data-item><figure class="member"><span class="tape {tape}" aria-hidden="true"></span><div class="media media--ratio" style="--ratio:4 / 5" data-initials="{ini}">{im}</div>{cap}</figure></li>'''
    team_items = "\n".join(member(i, n, c) for i, (n, c) in enumerate(TEAM, 1))
    team = f'''<section class="team" id="equipe" data-empty-hide>
  {bg("fundos/equipe", "Textura de fundo da seção Equipe")}
  <div class="container"><h2 class="title-xl reveal">Equipe <span>JACB</span></h2></div>
  <div class="carousel" data-carousel role="region" aria-roledescription="carrossel" aria-label="Equipe JACB">
    <ul class="carousel__track" tabindex="0" style="list-style:none">
{team_items}
    </ul>
    <div class="carousel__ctrl">
      <button type="button" class="carousel__btn" data-prev aria-label="Anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
      <button type="button" class="carousel__btn" data-next aria-label="Próximo"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
    </div>
  </div>
</section>'''

    # ordem igual ao Figma (esquerda → direita)
    parts = [
        ("01", "Ativo 9"), ("02", "Ativo 8"), ("03", "Ativo 7"), ("04", "WhatsApp Image 2025-12-02 at 19.00.13"),
        ("05", "Ativo 4"), ("06", "Ativo 2"), ("07", "Ativo 5"), ("08", "Ativo 6"), ("09", "Ativo 3"), ("10", "Ativo 1"),
    ]
    def group(hidden=False):
        imgs = "".join(img(f"home/parceiro-{n}", f"Logotipo de parceiro {int(n)}",
                           f"Logo de parceiro nº {int(n)} (camada “{l}” no Figma)",
                           "PNG com fundo transparente, ~600 px de largura", ext="png", optional=True)
                       for n, l in parts)
        attr = ' aria-hidden="true"' if hidden else ''
        return f'<div class="logos__group"{attr}>{imgs}</div>'
    partners = f'''<section class="partners" id="parceiros" data-empty-hide>
  <div class="container"><h2>Nossos parceiros</h2></div>
  <div class="logos" aria-label="Logotipos dos parceiros"><div class="logos__track">{group()}{group(True)}</div></div>
</section>'''

    body = "\n".join([hero, quem, values, projects, especies, team, partners])
    page("index.html", "Jaguaracambé — Pesquisa e educação unidas pela conservação",
         "Associação não governamental que desenvolve e apoia ações para a conservação da biodiversidade do Cerrado, com pesquisa, educação ambiental e monitoramento de fauna.",
         "home", body)

home()

# ================================================================ ESPÉCIES
def page_head(h1, lead="", kicker="", tone="#345628", bgs="", extra=""):
    l = f'<p class="page-head__lead">{lead}</p>' if lead else ""
    return f'''<header class="page-head" style="--tone:{tone}">
  {bgs}
  <div class="page-head__inner">
    <h1>{h1}</h1>
    {l}
    {extra}
  </div>
</header>'''

HEAD_BG = lambda: bg("fundos/cabecalho-especies", "Textura de pegadas do topo das páginas de espécies (usada em todas)")

def italicize(txt, names):
    for n in names:
        txt = txt.replace(f"({n})", f"(<em>{n}</em>)")
    return txt

def species_page(fname, key, h1, intro, tone, desc, items):
    CUR["page"] = h1
    chips = "".join(f'<a class="chip" href="#{s["slug"]}">{s["name"]}</a>' for s in items)
    arts = []
    for n, s in enumerate(items):
        ptxt = [italicize(p, [s["sci"], "Puma concolor"]) for p in s["p"]]
        rev = " species--rev" if n % 2 else ""
        arts.append(f'''<article class="species{rev}" id="{s["slug"]}">
  <div class="container species__grid">
    <figure class="species__figure reveal">
      {media("especies/" + s["slug"], f'{s["name"]} ({s["sci"]})', f'Foto — {s["name"]}', "1600 px de largura (vertical 4:5 fica melhor)", cls="species__photo", ratio="4 / 5", zoom=True)}
      <figcaption class="credit">{esc(s["credit"])}</figcaption>
    </figure>
    <div class="species__content">
      <header class="reveal">
        <h2 class="species__name">{s["name"]}</h2>
        <p class="species__sci">{s["sci"]}</p>
      </header>
      <div class="species__text copy reveal">
{paras(ptxt)}
      </div>
      <div class="species__map reveal">
        {media("especies/" + s["slug"] + "-mapa", f'Mapa de distribuição de {s["name"]} ({s["sci"]})', f'Mapa de distribuição — {s["name"]}', "GIF (ou PNG/JPG), 1600 px de largura, mapa inteiro com legenda", ext="gif", natural=True, zoom=True)}
      </div>
    </div>
  </div>
</article>''')
    body = f'''{page_head(h1, intro, "Espécies", tone, bgs=bg("home/especie-" + key, "Foto do cartão " + h1 + " (também usada no topo desta página)") + HEAD_BG(), extra=f'<nav class="chips" aria-label="Espécies desta página">{chips}</nav>')}
{chr(10).join(arts)}'''
    page(fname, f"{h1} — Jaguaracambé", desc, key, body)

species_page("canideos.html", "canideos", "Canídeos",
  "Grupo de mamíferos que inclui espécies como lobos, cachorros-do-mato e raposinhas, conhecidos por sua agilidade e papel essencial no equilíbrio dos ecossistemas.",
  "#4e933b", "Conheça os canídeos do Cerrado: cachorro-do-mato, cachorro-vinagre, lobo-guará e raposinha-do-campo.",
  [
    dict(slug="cachorro-do-mato", name="Cachorro-do-mato", sci="Cerdocyon thous", credit="Foto: Arthur / JACB", p=[
      "O cachorro-do-mato (Cerdocyon thous), também conhecido por graxaim-do-mato, lobinho e raposinha, é um canídeo de médio porte de ampla distribuição geográfica, presente em todos os biomas brasileiros e em uma extensa variedade de habitats.",
      "O indivíduo adulto tem peso que varia entre os 4 e 8 kg, possui uma pelagem de coloração cinza, com tonalidades amareladas e uma linha preta na região dorsal que se estende da nuca até a cauda, as extremidades dos membros e as pontas das orelhas também adotam essa coloração.",
      "A espécie é generalista e flexível em uso de hábitat e dieta. Sendo onívoros, alimentam-se de frutos, insetos, crustáceos, pequenos mamíferos, aves, répteis, anfíbios e ovos de diversas espécies e podem atuar como dispersores de sementes, tanto de frutas nativas como cultivadas.",
      "São monogâmicos, vivendo em casais ou grupos familiares estendidos. A gestação é de 56 dias, nascendo de 3 a 6 filhotes que recebem cuidado de ambos os pais.",
      "É uma das espécies mais frequentes nos registros e uma das espécies de mamíferos que mais sofrem com atropelamentos e doenças advindas de animais domésticos."]),
    dict(slug="cachorro-vinagre", name="Cachorro-vinagre", sci="Speothos venaticus", credit="Foto: João Marcos Rosa/Veja", p=[
      "O cachorro-vinagre é um canídeo de pequeno a médio porte, encontrado principalmente na Amazônia, Cerrado e Mata Atlântica. É conhecido por sua aparência compacta, focinho curto e pelagem castanho-avermelhada, que lhe dá o nome popular.",
      "Os adultos pesam entre 4 e 7 kg, possuem pernas curtas e cauda curta, adaptações que facilitam o deslocamento em ambientes densos e úmidos.",
      "A espécie costuma viver em grupos familiares e apresenta comportamento social cooperativo, incluindo caça em conjunto. Alimenta-se de pequenos mamíferos, aves, répteis e também frutos.",
      "Prefere áreas florestadas próximas a cursos d’água e é um excelente nadador. Sua reprodução ocorre ao longo do ano, com ninhadas de até 6 filhotes.",
      "É considerada vulnerável, sofrendo com a fragmentação de habitat e doenças transmitidas por cães domésticos."]),
    dict(slug="lobo-guara", name="Lobo-guará", sci="Chrysocyon brachyurus", credit="Foto: Catarina Tokatjian", p=[
      "O Lobo-guará (Chrysocyon brachyurus) é o maior canídeo da América do Sul, podendo atingir até um metro de altura e pesar 30 quilos.",
      "Conhecido por suas pernas longas e seu pelo dourado. É considerado o símbolo do Cerrado, apesar de ocorrer em outros biomas.",
      "É uma espécie que necessita de grandes extensões de áreas de vida, ocorrendo em habitats abertos, como áreas de campos e matas de capoeira.",
      "Alimenta-se principalmente de pequenos animais (insetos, roedores e aves) e frutos silvestres, é um importante dispersor de sementes. O fruto da lobeira, fruta-do-lobo, tem esse nome popular por ser um dos alimentos do lobo-guará.",
      "A espécie tem hábito predominantemente solitário, podendo ser observado em pares na época reprodutiva e durante os primeiros meses da prole, com períodos de maior atividade noturnos, com maior pico de atividades no crepúsculo e na alvorada."]),
    dict(slug="raposinha-do-campo", name="Raposinha-do-campo", sci="Lycalopex vetulus", credit="Foto: Marisa / JACB", p=[
      "A raposinha-do-campo é o menor canídeo brasileiro, endêmico do Cerrado. Tem ampla adaptação aos campos limpos, veredas e áreas abertas do bioma.",
      "O adulto pesa entre 2,5 e 4 kg e possui pelagem acinzentada, com tons amarelados e cauda espessa e escura na ponta.",
      "Alimenta-se de insetos, pequenos vertebrados, frutos e raízes, desempenhando papel importante na dispersão de sementes e no controle de presas pequenas.",
      "É uma espécie solitária, de hábitos crepusculares e noturnos, utilizando tocas naturais ou cavidades no solo como abrigo.",
      "A espécie sofre ameaças crescentes relacionadas ao atropelamento, expansão agrícola e perda do Cerrado."]),
  ])

species_page("felideos.html", "felideos", "Felídeos",
  "Família dos felinos selvagens, como onças e gatos-do-mato, marcada por predadores silenciosos, fortes e fundamentais para controlar populações de presas.",
  "#d3581a", "Conheça os felídeos do Cerrado: gatos-do-mato, jaguarundi, jaguatirica, onça-parda e onça-pintada.",
  [
    dict(slug="gato-do-mato-pequeno", name="Gato-do-mato-pequeno", sci="Leopardus tigrinus", credit="Foto: Gustavo Pedro", p=[
      "O gato-do-mato-pequeno é um felino de pequeno porte distribuído por diversos biomas, incluindo Cerrado, Mata Atlântica e Caatinga.",
      "Mede entre 45 e 80 cm (incluindo a cauda) e pesa entre 1,5 e 3 kg. A pelagem é amarelada com manchas escuras pequenas, auxiliando na camuflagem em ambientes densos.",
      "A espécie é predominantemente noturna e muito discreta, ocupando áreas florestadas, matas de galeria e trechos bem preservados de vegetação.",
      "Alimenta-se de pequenos mamíferos, aves, répteis e insetos. A reprodução pode ocorrer ao longo do ano, com ninhadas de 1 a 3 filhotes.",
      "A espécie vem sendo ameaçada pela perda de habitat e pela hibridização com gatos domésticos."]),
    dict(slug="gato-maracaja", name="Gato-maracajá", sci="Leopardus wiedii", credit="Foto: Joël Sartore, National Geographic Photo Ark", p=[
      "O gato-maracajá é um felino arborícola de médio porte, conhecido por sua grande agilidade nas árvores.",
      "O adulto mede entre 48 e 79 cm (mais até 55 cm de cauda) e pesa de 2,5 a 5 kg. Apresenta olhos grandes, cauda longa e pelagem amarelada com manchas arredondadas.",
      "Habita florestas densas e áreas bem preservadas, sendo menos tolerante a ambientes abertos. Tem hábitos noturnos e dieta composta por aves, pequenos mamíferos e répteis, podendo caçar também no dossel.",
      "A espécie se reproduz com ninhadas de 1 a 2 filhotes e depende fortemente de ambientes florestais contínuos.",
      "A espécie também vem sofrendo com a fragmentação e o desmatamento."]),
    dict(slug="jaguarundi", name="Jaguarundi", sci="Herpailurus yagouaroundi", credit="Foto: Gabriel Arroyo", p=[
      "O jaguarundi ou gato-mourisco (Herpailurus yagouaroundi) é uma espécie de felino que habita florestas de planícies e matas, utiliza ambientes florestais primários e secundários, restingas, cerrado, manguezais e plantações de eucalipto.",
      "Possui corpo alongado, cauda longa e orelhas curtas. A coloração da espécie varia entre pardo-avermelhado a cinza escura, sendo essa variação associada ao tipo de habitat, em ambientes abertos a coloração é mais clara e em ambientes florestais a coloração é mais escura.",
      "Possui hábito predominantemente diurno. A dieta é carnívora e compreende mamíferos de pequeno e médio porte (terrestres e arborícolas), aves, cobras, lagartos e anfíbios.",
      "Segundo a lista nacional oficial de espécies da fauna ameaçadas de extinção, o jaguarundi é considerado ameaçado na categoria Vulnerável (VU).",
      "A espécie já foi considerada do gênero Puma, assim como as onças-pardas (Puma concolor), porém dadas certas incertezas filogenéticas e outras diferenças morfológicas e comportamentais, o grupo de especialistas em felídeos, a IUCN SSC Cat, mantém essa espécie no gênero Herpailurus."]),
    dict(slug="jaguatirica", name="Jaguatirica", sci="Leopardus pardalis", credit="Foto: Instituto Pró-Carnívoros", p=[
      "A jaguatirica é um felino de porte médio amplamente distribuído pelo Brasil e pela América Latina.",
      "O adulto mede entre 70 e 100 cm (mais 40 - 45 cm de cauda) e pesa de 7 a 15 kg. A pelagem é marcada por manchas escuras alongadas e rosetas únicas em cada indivíduo.",
      "Habita diversos ambientes, como florestas, Cerrado, manguezais e matas ciliares. É predominantemente noturna e solitária.",
      "Sua dieta inclui pequenos mamíferos, aves, répteis e anfíbios. A reprodução ocorre ao longo do ano, com ninhadas de 1 a 2 filhotes.",
      "Assim como os outros felídeos, a espécie também sofre impactos por atropelamentos, caça ilegal e perda de habitat."]),
    dict(slug="onca-parda", name="Onça-parda", sci="Puma concolor", credit="Foto: Reprodução", p=[
      "A onça-parda é um dos maiores felinos das Américas, com grande capacidade de adaptação a diferentes biomas.",
      "Os adultos pesam entre 30 e 70 kg e medem de 1,5 a 2,4 m de comprimento total. A pelagem é uniforme, variando de bege a castanho-avermelhado.",
      "A espécie utiliza áreas florestais, serras, ambientes rupestres e campos, sendo geralmente solitária e de hábitos crepusculares.",
      "É um predador versátil, alimentando-se de mamíferos de médio porte, aves e répteis. A reprodução pode ocorrer ao longo do ano, com ninhadas de 1 a 3 filhotes.",
      "A espécie enfrenta forte pressão devido a conflitos com humanos e fragmentação de habitat."]),
    dict(slug="onca-pintada", name="Onça-pintada", sci="Panthera onca", credit="Foto: Divulgação/Roberto Lorenzo", p=[
      "A onça-pintada é o maior felino das Américas e um predador de topo fundamental para o equilíbrio ecológico.",
      "Os adultos podem pesar entre 45 e 100 kg (chegando a mais em algumas regiões) e possuem pelagem amarela com rosetas negras e centro claro.",
      "Ocorre em florestas, matas ciliares, áreas alagáveis e regiões de Cerrado. É solitária, territorialista e de hábitos principalmente crepusculares e noturnos.",
      "Sua dieta inclui mamíferos de médio e grande porte, como capivaras, queixadas e veados, além de répteis.",
      "A espécie é vulnerável, sendo ameaçada pela perda de habitat, perseguição e redução de presas naturais."]),
  ])

species_page("mefitideos.html", "mefitideos", "Mefitídeos",
  "Mamíferos famosos por suas glândulas odoríferas, como o cangambá. Mesmo discretos, têm papel importante no controle de insetos e pequenos vertebrados.",
  "#345628", "Conheça os mefitídeos do Cerrado: a jaritataca e seu papel no controle de insetos e pequenos vertebrados.",
  [
    dict(slug="jaritataca", name="Jaritataca", sci="Conepatus semistriatus", credit="Foto: Egberto Araújo", p=[
      "A jaritataca (Conepatus semistriatus) é um mamífero terrestre de pequeno porte que habita principalmente áreas de vegetações abertas.",
      "Possui uma coloração muito característica pela faixa branca que sai da cabeça, divide-se em duas e vai até a cauda, o resto do corpo com coloração preta ou marrom escura e a cauda branca volumosa. O corpo mede entre 30 e 52 cm, a cauda entre 14 e 30 cm e pesa entre 2 e 4 kg.",
      "É um animal solitário, podendo ser encontrado em pares na época reprodutiva. Sua dieta é onívora e generalista, alimentando-se principalmente de insetos e outros invertebrados, podendo ainda ingerir pequenos vertebrados, como lagartos e até algumas serpentes.",
      "Quando ameaçado esse animal lança uma substância volátil e fétida, produzida por glândulas perianais, para se defender."]),
  ])

species_page("mustelideos.html", "mustelideos", "Mustelídeos",
  "Inclui lontras, furões e iraras. São ágeis, curiosos e excelentes caçadores, contribuindo para regular populações de animais aquáticos e terrestres.",
  "#e59117", "Conheça os mustelídeos: ariranha, furão-pequeno, irara e lontra-neotropical.",
  [
    dict(slug="ariranha", name="Ariranha", sci="Pteronura brasiliensis", credit="Foto: Reprodução", p=[
      "A ariranha, também chamada de lontra-gigante, é um mustelídeo semiaquático de comportamento social complexo.",
      "O adulto mede entre 1,5 e 1,8 m e pode pesar até 30 kg, sendo a maior espécie de lontra do mundo.",
      "Vive em grupos familiares cooperativos que ocupam trechos de rios preservados, lagos e áreas alagáveis.",
      "Alimenta-se principalmente de peixes, além de crustáceos e pequenos vertebrados aquáticos.",
      "Constrói tocas e plataformas nas margens dos rios e utiliza vocalizações variadas para comunicação.",
      "A espécie está ameaçada pela degradação dos ambientes aquáticos, assoreamento e conflitos com pesca."]),
    dict(slug="furao-pequeno", name="Furão-pequeno", sci="Galictis cuja", credit="Foto: Propriedade de Native / Embrapa", p=[
      "O furão (Galictis cuja) é um pequeno carnívoro da família dos mustelídeos. A espécie mede entre 44 – 68 cm e possui hábitos predominantemente diurnos, à noite costuma se esconder em tocas feitas em troncos.",
      "Possui extrema agilidade e também é considerado um excelente nadador.",
      "Sua dieta é composta de pequenos mamíferos, aves, ovos e répteis.",
      "Habita campos abertos geralmente próximos de água e florestas."]),
    dict(slug="irara", name="Irara", sci="Eira barbara", credit="Foto: Reprodução", p=[
      "A irara (Eira barbara) é uma espécie de mamífero da família dos mustelídeos, mesma família das ariranhas, dos furões e das lontras.",
      "A espécie é onívora, e o hábito de alimentar-se de mel também lhe confere o nome de papa-mel, além disso, alimenta-se de frutas, insetos, pequenos vertebrados (a maioria arborícola), aves e pequenos mamíferos.",
      "O olfato é o método principal no forrageamento para detecção de presas.",
      "Com hábitos tipicamente florestais e padrão de atividade diurno, possui ampla distribuição no Brasil, ocorrendo em todos os biomas."]),
    dict(slug="lontra-neotropical", name="Lontra-neotropical", sci="Lontra longicaudis", credit="Foto: Carlos Sanchez", p=[
      "A lontra-neotropical é um mamífero semiaquático encontrado em rios, córregos e áreas alagadas da América do Sul.",
      "Os adultos medem entre 90 e 130 cm e pesam de 5 a 15 kg. Possuem corpo alongado, cauda espessa e pelagem marrom com tons mais claros na região do pescoço.",
      "É uma espécie solitária, com hábitos crepusculares e noturnos, alimentando-se principalmente de peixes e crustáceos.",
      "A lontra utiliza tocas naturais nas margens e depende de matas ciliares preservadas.",
      "A espécie sofre impactos por poluição hídrica, barragens, caça e redução da qualidade dos corpos d’água."]),
  ])

species_page("procionideos.html", "procionideos", "Procionídeos",
  "Mamíferos curiosos e muito adaptáveis, como o quati e o mão-pelada, conhecidos pela esperteza, pelas mãos hábeis e pelo papel na dispersão de sementes.",
  "#345628", "Conheça os procionídeos do Cerrado: mão-pelada e quati.",
  [
    dict(slug="mao-pelada", name="Mão-pelada", sci="Procyon cancrivorus", credit="Foto: Mario Roberto Durán Ortiz", p=[
      "O mão-pelada é um mamífero da ordem Carnivora e família Procyonidae.",
      "A máscara preta que desce dos olhos à mandíbula e a cauda longa com anéis escuros são características marcantes da espécie, além da coloração cinza.",
      "Possui hábitos noturnos e vive em florestas com fontes de água próximas.",
      "A espécie é onívora e se alimenta de frutos, animais aquáticos (peixes, crustáceos e moluscos), aves, répteis e pequenos mamíferos.",
      "O nome popular da espécie se dá pelas mãos nuas, com pouquíssimos pelos que são bastante habilidosas para manipular alimentos."]),
    dict(slug="quati", name="Quati", sci="Nasua nasua", credit="Foto: Gabriella Vidal Carnielli", p=[
      "O quati é um mamífero da família dos procionídeos, reconhecido pelo focinho alongado, cauda anelada e comportamento social marcante.",
      "Os adultos pesam de 3 a 7 kg e medem entre 40 e 70 cm, com cerca de 50 cm adicionais de cauda.",
      "As fêmeas vivem em bandos numerosos, enquanto machos adultos são geralmente solitários.",
      "A espécie é onívora, alimentando-se de insetos, frutos, pequenos vertebrados e ovos.",
      "Habita florestas, cerrados e áreas abertas, adaptando-se bem a ambientes alterados.",
      "Embora seja de menor preocupação, a espécie enfrenta ameaças relacionadas a atropelamentos, perda de habitat e conflitos ocasionais com humanos."]),
  ])

# ================================================================ EDUCAÇÃO
def educacao():
    CUR["page"] = "Educação Ambiental"
    body = f'''{page_head("Educação Ambiental", "", "Projeto", "#345628", bgs=img("educacao/destaque", "Atividade de educação ambiental da Jaguaracambé", "Foto grande do topo da página (também é o destaque)", "2400 px de largura", cls="bg", loading="eager") + bg("fundos/educacao-topo", "Textura de fundo do topo de Educação Ambiental"))}

<section class="section">
  <div class="narrow intro-block reveal">
    <h2 class="title-h2">O que é Educação Ambiental?</h2>
    <p class="lead copy">A Educação Ambiental envolve os processos pelos quais indivíduos e comunidades desenvolvem valores, conhecimentos, habilidades e atitudes voltadas à conservação do meio ambiente, bem comum e essencial à qualidade de vida e à sustentabilidade do planeta. Na Jaguaracambé, a Educação Ambiental é um dos pilares que orientam nossas ações. Está presente em todos os projetos e reflete nossa crença de que o conhecimento é o primeiro passo para compreender o mundo, reconhecer sua biodiversidade e agir pela sua preservação.</p>
  </div>
</section>

<section class="section section--paper2" style="padding-block:clamp(24px,4vw,56px)">
  <div class="container split">
    <div class="split__text reveal">
      <h2 class="title-h2">Nosso trabalho em Educação Ambiental</h2>
      <p class="copy lead">Acreditamos que só é possível conservar aquilo que se conhece. Por isso, buscamos reduzir o analfabetismo ambiental, aproximando as pessoas da natureza e estimulando reflexões sobre o papel de cada um na conservação do meio ambiente.</p>
    </div>
    <div class="split__media reveal">{media("educacao/trabalho-1", "Atividade de educação ambiental", "Foto — linha 1 (Nosso trabalho em EA)", "1400 px de largura", ratio="485 / 354")}</div>
  </div>
  <div class="container split split--rev" style="margin-top:clamp(32px,5vw,72px)">
    <div class="split__text reveal">
      <p class="copy lead">Hoje, o trabalho de Educação Ambiental da Jaguaracambé acontece por meio de palestras em escolas e universidades, ações em eventos, atividades em campo e conteúdos educativos nas redes sociais. Essas iniciativas fortalecem a consciência crítica e promovem mudanças de atitude em favor da sustentabilidade e da biodiversidade, com foco especial no Cerrado, bioma que abrigamos e protegemos.</p>
    </div>
    <div class="split__media reveal">{media("educacao/trabalho-2", "Palestra de educação ambiental", "Foto — linha 2 (palestras e ações)", "1400 px de largura", ratio="470 / 322")}</div>
  </div>
  <div class="container split" style="margin-top:clamp(32px,5vw,72px)">
    <div class="split__text reveal">
      <p class="statement">Nosso objetivo é despertar o interesse, o respeito e o sentimento de pertencimento ao meio ambiente, unindo conhecimento, sensibilização e ação.</p>
    </div>
    <div class="split__media reveal">{media("educacao/trabalho-3", "Crianças em atividade ao ar livre", "Foto — linha 3 (nosso objetivo)", "1400 px de largura", ratio="470 / 320")}</div>
  </div>
</section>'''
    page("educacao-ambiental.html", "Educação Ambiental — Jaguaracambé",
         "Conheça o trabalho de Educação Ambiental da Jaguaracambé: palestras, ações em eventos, atividades em campo e conteúdos educativos com foco no Cerrado.",
         "educacao", body)
educacao()

# ================================================================ AVALIAÇÃO SANITÁRIA
def facts(items):
    kinds = [("cream", "-2deg", '<span class="tape tape--y" aria-hidden="true"></span>'),
             ("orange", "1.5deg", '<span class="clip" aria-hidden="true"></span>'),
             ("grid", "-1deg", '<span class="tape tape--g" aria-hidden="true"></span>'),
             ("green", "2deg", '<span class="pin" aria-hidden="true"></span>')]
    cells = "\n".join(
        f'    <li class="fact fact--{kinds[i % 4][0]}" style="--rot:{kinds[i % 4][1]}">{kinds[i % 4][2]}<div class="fact__in"><strong>{n}</strong><span>{t}</span></div></li>'
        for i, (n, t) in enumerate(items))
    return f'<div class="container"><ul class="facts reveal">\n{cells}\n  </ul></div>'

def rowhead(title, inner):
    return f'''<section class="section rowsec">
  <div class="container rowhead">
    <h2 class="title-h2 rowhead__t reveal">{title}</h2>
    <div class="rowhead__b reveal">
{inner}
    </div>
  </div>
</section>'''

def duo(text_html, media_html, rev=False, cls=""):
    r = " duo--rev" if rev else ""
    return f'''<div class="container duo{r} {cls}">
  <div class="duo__text reveal">
{text_html}
  </div>
  <div class="duo__media reveal">{media_html}</div>
</div>'''

def avaliacao():
    CUR["page"] = "Avaliação Sanitária"
    head = page_head("Avaliação Sanitária", "", "", "#345628",
        bgs=img("avaliacao/topo", "", "Foto grande do topo da página", "2400 px de largura", optional=True, cls="bg", loading="eager"))
    s1 = rowhead("O projeto", '''      <p class="lead copy">A proximidade das áreas preservadas com áreas urbanas e rurais vêm possibilitando um contato maior entre as espécies de animais silvestres com os animais domésticos e humanos. Esse fator aliado à crise da biodiversidade e à diminuição das espécies, favorece a adaptação de microrganismos causadores de doenças, o que consequentemente pode facilitar o surgimento de novas enfermidades. Além disso, o estabelecimento de doenças infecciosas pode contribuir para a extinção local de várias espécies de animais selvagens, o que por sua vez, também ocasiona a redução das populações de espécies.</p>
      <p class="copy">Todos esses fatores estão diretamente relacionados ao conceito de Saúde Única, que reconhece a importância do equilíbrio entre a saúde humana, animal e ambiental para que sejam estabelecidas políticas públicas adequadas de prevenção e controle de enfermidades. Com o objetivo de contribuir com informações sanitárias, necessárias tanto para a promoção de estratégias mais eficazes de conservação de fauna, quanto para o estabelecimento de políticas diretamente ligadas à saúde pública, os pesquisadores da Jaguaracambé vêm desenvolvendo projetos de pesquisa e investigação de agentes infecciosos que podem ser encontrados tanto em animais selvagens, quanto domésticos que circulam em unidades de conservação e áreas preservadas.</p>''')
    wide = f'<div class="container reveal">{media("avaliacao/foto-1", "Pesquisadores em campo", "Foto — faixa larga (Saúde Única)", "2000 px de largura (paisagem, 21:9)", ratio="21 / 9", cls="media--wide", zoom=True)}</div>'
    nums = facts([("3º", "ano de execução do projeto"), ("8", "campanhas de expedição no primeiro ano"),
                  ("10", "carnívoros silvestres capturados no segundo ano"), ("14", "carnívoros domésticos no segundo ano (13 cães e 1 gato)")])
    s2 = f'''<section class="section">
{duo("""    <h2 class="title-h2">Parcerias</h2>
    <p class="copy lead">Atualmente em seu terceiro ano de execução, o projeto de avaliação sanitária de carnívoros em Unidades de Conservação (UCs) do Distrito Federal é realizado pela OSC Jaguaracambé em rede com a Fundação Grupo Esquel Brasil, com financiamento obtido por emenda parlamentar. Consolidando uma trajetória de sucesso, o projeto contou com a parceria da Secretaria do Meio Ambiente (SEMA-DF) em seus dois primeiros anos e, nesta nova etapa, segue em colaboração direta com a Fundação Jardim Zoológico de Brasília (FJZB).</p>
    <div class="btn-row"><a class="btn btn--orange" href="https://drive.google.com/file/d/1NDI_cFNR0QHdIKiR1FNuY2cR_MV0y5_I/view" target="_blank" rel="noopener">Termo de Fomento - SEMA DF</a></div>""",
   media("avaliacao/foto-2", "Equipe em atividade de captura e avaliação", "Foto — parcerias (terceiro ano)", "1400 px de largura", ratio="4 / 3", zoom=True))}
</section>'''
    s3 = f'''<section class="section section--paper2">
{duo("""    <h2 class="title-h2">Expedições em campo</h2>
    <p class="copy">No primeiro ano foram executadas 8 campanhas de expedição para colheita de amostras biológicas, sendo 2 financiadas por recursos obtidos pela Jaguaracambé. No segundo ano, houve um total de 10 carnívoros silvestres capturados e 14 carnívoros domésticos, incluindo 13 cães e 1 gato. As UCs trabalhadas no segundo ano de projeto foram: Estação Ecológica de Águas Emendadas (ESEC-AE), Parque Nacional de Brasília (PNB) e Área de Proteção Ambiental (APA) da Cafuringa.</p>
    <p class="copy">Neste trabalho estão sendo realizadas expedições periódicas em UCs do Distrito Federal, com o objetivo de capturar as espécies alvo (Ordem Carnívora), para a colheita de amostras de material biológico, necessários para avaliação clínica e pesquisa diagnóstica de agentes infecciosos. As capturas são feitas com todo o cuidado para que não ocorra nenhum tipo de intercorrência com os animais, que são soltos após plena recuperação anestésica, no mesmo local de captura.</p>""",
   media("avaliacao/foto-3", "Animal silvestre sendo avaliado", "Foto — expedições (campanhas)", "1400 px de largura", ratio="4 / 5", zoom=True), rev=True)}
</section>'''
    body = "\n".join([head, s1, wide, nums, s2, s3])
    page("avaliacao-sanitaria.html", "Avaliação Sanitária — Jaguaracambé",
         "Projeto de avaliação sanitária de carnívoros em Unidades de Conservação do Distrito Federal, com foco em Saúde Única.",
         "avaliacao", body)
avaliacao()

# ================================================================ MONITORAMENTO
def monitoramento():
    CUR["page"] = "Monitoramento"
    head = page_head("Monitoramento", "", "", "#345628",
        bgs=img("monitoramento/topo", "", "Foto grande do topo da página", "2400 px de largura", optional=True, cls="bg", loading="eager"))
    s1 = rowhead("O projeto", '''      <p class="lead copy">O projeto de monitoramento de fauna é desenvolvido em parceria com o Instituto Brasília Ambiental (Ibram) e ocorre de forma contínua, com revisões mensais, incluindo o período das expedições que envolvem o projeto de Avaliação Sanitária. As atividades são conduzidas em quatro unidades de conservação da região do Distrito Federal: Estação Ecológica de Águas Emendadas; Parque Nacional de Brasília; Área de Proteção Ambiental da Cafuringa e Parque Distrital dos Pequizeiros.</p>
      <p class="copy">O monitoramento é realizado através de armadilhas fotográficas, que é um dispositivo que registra fotos e vídeos, funciona por sensor de movimento e calor, fica ativo 24h, por vários dias e armazena os arquivos em cartão SD. O método de monitoramento por armadilha fotográfica é eficiente nos estudos de mamíferos de médio e grande porte e permite identificar com precisão as espécies. O equipamento é instalado em locais com maior probabilidade de registros das espécies do local e esses locais são selecionados de acordo com os indícios da fauna, como fezes e pegadas.</p>''')
    wide = f'<div class="container reveal">{media("monitoramento/foto-1", "Armadilha fotográfica instalada no Cerrado", "Foto — faixa larga (armadilhas fotográficas)", "2000 px de largura (paisagem, 21:9)", ratio="21 / 9", cls="media--wide", zoom=True)}</div>'
    nums = facts([("4", "unidades de conservação monitoradas"), ("24h", "de câmera ativa, por vários dias"),
                  ("Mensal", "revisão das armadilhas"), ("3 anos", "de acordo de cooperação com o Ibram")])
    s2 = f'''<section class="section">
{duo("""    <h2 class="title-h2">Parceria Jaguaracambé &amp; Brasília Ambiental</h2>
    <p class="copy">A Jaguaracambé firmou uma parceria com o Instituto Brasília Ambiental para fortalecer o monitoramento da fauna do Cerrado. Esse acordo de cooperação tem duração de três anos e busca expandir os estudos sobre médios e grandes mamíferos na região, contribuindo para a preservação da biodiversidade. O monitoramento da fauna é essencial para identificar espécies, mapear corredores ecológicos e desenvolver estratégias eficazes de conservação. Além disso, a parceria inclui iniciativas de educação ambiental, intercâmbio científico e capacitação de profissionais na área. Para mais detalhes sobre o Acordo de Cooperação e o Plano de Trabalho, estão disponíveis os documentos correspondentes abaixo:</p>
    <div class="btn-row">
      <a class="btn btn--orange" href="#" data-link-pendente aria-disabled="true">Acordo de Cooperação nº1/2024</a>
      <a class="btn btn--orange" href="#" data-link-pendente aria-disabled="true">Plano de Trabalho</a>
    </div>""",
   media("monitoramento/foto-2", "Reunião da parceria com o Instituto Brasília Ambiental", "Foto — parceria com o Brasília Ambiental", "1400 px de largura", ratio="4 / 3", zoom=True))}
</section>'''
    s3 = f'''<section class="section section--paper2">
{duo("""    <h2 class="title-h2">Importância dos dados</h2>
    <p class="copy">Este trabalho é importante para a produção de dados relevantes para uma grande diversidade de pesquisas. Estimar a riqueza e composição de espécies, identificar espécies ameaçadas, endêmicas, raras ou cinegéticas, produzir lista de espécies, identificar possíveis impactos as espécies e produzir estratégias de conservação são alguns dos dados que este tipo de estudo pode gerar. Além disso, esses dados são de grande importância para o projeto de avaliação sanitária, pois através deles são selecionados os locais de instalação das armadilhas de captura, proporcionando assim uma maior chance de captura, uma vez que as espécies alvo foram registradas nas armadilhas fotográficas.</p>""",
   media("monitoramento/foto-3", "Registro de fauna por armadilha fotográfica", "Foto — importância dos dados", "1400 px de largura", ratio="4 / 3", zoom=True), rev=True)}
</section>'''
    body = "\n".join([head, s1, wide, nums, s2, s3])
    page("monitoramento.html", "Monitoramento de Fauna — Jaguaracambé",
         "Monitoramento de fauna com armadilhas fotográficas em unidades de conservação do Distrito Federal, em parceria com o Instituto Brasília Ambiental.",
         "monitoramento", body)
monitoramento()

# ================================================================ SOU EU, PEQUI
def video_slot(n, label):
    f = f"assets/video/pequi-{n:02d}.mp4"
    return f'''<div class="vid" data-video>
  <video controls preload="metadata" playsinline><source src="{f}" type="video/mp4"></video>
  <p class="vid__empty">Falta o vídeo:<br>{f}</p>
</div>'''

def pequi():
    CUR["page"] = "Sou eu, Pequi"
    arrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    head = page_head("Sou eu, Pequi!",
        "Pequi foi uma loba-guará que marcou profundamente o trabalho da equipe da Jaguaracambé. Sua trajetória começou com um resgate delicado. Ela e os irmãos foram encontrados após a morte da mãe e receberam acolhimento imediato.",
        "", "#345628",
        bgs=img("pequi/topo", "", "Foto grande do topo da página", "2400 px de largura", optional=True, cls="bg", loading="eager"))
    nums = facts([("14 meses", "de preparo para a vida livre"), ("14/04/2023", "o portão foi aberto"),
                  ("+2 kg", "engordou em vida livre"), ("8 meses", "vivendo livre no Cerrado")])
    nums = nums.replace('class="facts reveal"', 'class="facts facts--lift reveal"')

    def chapter(n, title, text, photo, rev=False):
        return f'''<section class="chapter{' chapter--rev' if rev else ''}">
  <div class="container chapter__grid">
    <div class="chapter__text reveal">
      <h2>{title}</h2>
{text}
    </div>
    <div class="chapter__media reveal">{photo}</div>
  </div>
</section>'''
    story = "\n".join([
        chapter(1, "Os primeiros meses",
            '      <p class="lead copy">Com o apoio do Zoológico de Brasília e do Parque Vida Cerrado, Pequi e os irmãos receberam cuidados dedicados durante os primeiros meses de vida. A filhote mais miúda da ninhada mostrou cedo uma vontade enorme de viver. Ela era muito gulosa e usou esse entusiasmo para crescer, se fortalecer e alcançar o desenvolvimento dos irmãos.</p>',
            media("pequi/foto-1", "Pequi, loba-guará, ainda filhote", "Foto — os primeiros meses", "1400 px de largura", ratio="4 / 5", zoom=True)),
        chapter(2, "Preparo para a liberdade",
            '      <p class="lead copy">Durante 14 meses, Pequi recebeu frutos do Cerrado, aprendeu a caçar, reconhecer cheiros, marcar território e se movimentar com eficiência ao longo do dia. Ela formou hábitos fundamentais para viver fora do recinto, sempre observada por câmeras e por uma equipe preparada para acompanhar sua evolução.</p>',
            media("pequi/foto-3", "Pequi durante o período de preparo", "Foto — preparo para a liberdade", "1400 px de largura", ratio="4 / 5", zoom=True), rev=True),
        chapter(3, "A soltura",
            '      <p class="lead copy">Antes da soltura, Pequi recebeu um colar GPS, ferramenta que permitiu acompanhar seus passos com precisão. <strong>Em 14 de abril de 2023, o portão foi aberto.</strong> Ela caminhou rumo ao Cerrado com segurança e iniciou uma fase de monitoramento que permitiu avaliar seus deslocamentos, seus locais de descanso e sua alimentação. Durante esse período em vida livre, <strong>engordou 2 kg</strong>, resultado que mostrou sua capacidade de adaptação e autonomia.</p>',
            media("pequi/foto-2", "Pequi solta no Cerrado", "Foto — a soltura", "1400 px de largura", ratio="4 / 5", zoom=True)),
    ])
    fim = f'''<section class="pequi-end">
  {bg("pequi/fundo-laranja", "Foto de fundo da faixa laranja (mistura com a cor laranja)")}
  <div class="container">
    <h2 class="reveal">Pequi viveu livre por pouco mais de oito meses.</h2>
    <div class="pequi-end__cols">
      <p class="reveal">Explorou uma grande área, demonstrou comportamento saudável e <b>confirmou que estava preparada para a vida fora do recinto.</b></p>
      <p class="reveal">Mesmo assim, encontrou o mesmo perigo que afeta lobos e muitas outras espécies: <b>as estradas.</b></p>
      <p class="reveal">Apesar de conhecer o fluxo e atravessar com cuidado, <b>foi atingida por um veículo durante a noite e não resistiu.</b></p>
    </div>
  </div>
</section>

<section class="quote">
  {bg("pequi/fundo-citacao", "Textura de fundo verde da citação")}
  <p class="reveal">A perda de Pequi interrompeu uma história que prometia muitos capítulos.</p>
  <p class="reveal">Ela se tornou símbolo da responsabilidade que temos diante dos riscos que impactam a fauna.</p>
</section>'''

    # Galeria: fotos e vídeos da Pequi (espaços para você preencher)
    gph = "\n".join(
        f'    <figure class="gal__item gal__item--{n}">{media(f"pequi/galeria-{n:02d}", "Foto da Pequi", f"Galeria da Pequi — foto {n}", "1600 px de largura", ratio="4 / 3", zoom=True, optional=(n > 3))}</figure>'
        for n in range(1, 7))
    gallery = f'''<section class="section gallery" id="galeria" data-empty-hide>
  <div class="container">
    <div class="sect-head reveal"><h2 class="title-xl">Pequi <span>em imagens</span></h2></div>
    <div class="gal__videos reveal">
      {video_slot(1, "Vídeo 1")}
      {video_slot(2, "Vídeo 2")}
    </div>
    <div class="gal reveal">
{gph}
    </div>
  </div>
</section>'''

    cards = [
        ("audiencia", "Audiência Pública por passagens de fauna",
         "A história da Pequi reforçou a urgência de garantir segurança para os animais que vivem no Cerrado. A Jaguaracambé atua em audiências públicas para defender a implementação de passagens de fauna em obras e rodovias.",
         "Assista a audiência", "Imagem do cartão Audiência Pública", "https://www.youtube.com/watch?v=CLG-a9FgJKI"),
        ("filme", "Filme Thiago e Ísis e os Biomas do Brasil",
         "A história da Pequi inspirou a criação de uma das partes do filme, que apresenta o Cerrado de forma sensível e educativa. A trajetória dela ajudou a construir a narrativa que mostra desafios enfrentados pela fauna e a importância da conservação.",
         "Assista na Netflix", "Imagem do cartão Filme Thiago e Ísis", "https://www.netflix.com/title/82788123"),
        ("livro", "Livro Pequi e o Cerrado Voador",
         "A vida da Pequi serviu como base para o livro, que transforma a história real da loba em uma obra que encanta crianças e adultos. O livro apresenta, de forma acessível, os desafios que ela enfrentou desde o resgate até a vida livre. O livro mantém viva a lembrança da Pequi e fortalece o legado de educação ambiental.",
         "Livro Digital", "Imagem do cartão Livro Pequi e o Cerrado Voador", "https://heyzine.com/flip-book/7e0e3e3705.html#page/1"),
    ]
    legado_cards = "\n".join(
        f'''    <article class="legacy-card reveal">
      <div class="legacy-card__media">{media("pequi/" + k, t, lbl, "1200 px de largura", ratio="4 / 3")}</div>
      <div class="legacy-card__body">
        <h3>{t}</h3>
        <p>{d}</p>
        <a class="btn btn--orange" href="{lk}" target="_blank" rel="noopener">{bt}</a>
      </div>
    </article>''' for k, t, d, bt, lbl, lk in cards)
    legado = f'''<section class="section legacy2">
  <div class="container">
    <div class="legacy2__head reveal">
      <h2 class="title-xl">Seu legado</h2>
      <p class="lead copy">O legado da Pequi continua vivo nas ações que nasceram a partir da sua história. A trajetória dela fortaleceu a defesa da fauna do Cerrado e inspirou iniciativas que ampliam a conscientização sobre conservação, segurança, educação ambiental e proteção de espécies ameaçadas. Esse legado segue ativo por meio de projetos que unem ciência, comunicação e mobilização social.</p>
    </div>
    <div class="legacy2__list">
{legado_cards}
    </div>
  </div>
</section>'''
    body = "\n".join([head, nums, story, fim, gallery, legado])
    page("sou-eu-pequi.html", "Sou eu, Pequi! — Jaguaracambé",
         "A história da Pequi, loba-guará resgatada, reabilitada e solta no Cerrado, e o legado que ela deixou para a conservação da fauna.",
         "pequi", body)
pequi()

# ================================================================ manifesto + guia + verificador
GROUP_TITLES = [
    ("marca", "Marca (logos, QR Code, ícone)"),
    ("fundos", "Texturas e fundos"),
    ("home", "Página inicial"),
    ("educacao", "Educação Ambiental"),
    ("pequi", "Sou eu, Pequi"),
    ("avaliacao", "Avaliação Sanitária"),
    ("monitoramento", "Monitoramento"),
    ("especies", "Espécies (foto + mapa de cada animal)"),
]

# itens de marca que não passam pelo helper img()
reg("marca/logo-nome-branco", "Logo só com o nome, branco (banner da página inicial)", "SVG ou PNG transparente, 1400 px de largura", False, "svg")
reg("marca/logo-horizontal-branco", "Logo horizontal com símbolo + nome, branco (cabeçalho sobre a foto e rodapé)", "SVG ou PNG transparente, 900 px de largura", False, "svg")
reg("marca/logo-horizontal-cor", "Logo horizontal com símbolo + nome, colorido (cabeçalho com fundo branco)", "SVG ou PNG transparente, 900 px de largura", False, "svg")
reg("marca/qrcode-pix", "QR Code do Pix (rodapé)", "PNG, 600×600 px", False, "png")
reg("marca/favicon", "Ícone da aba do navegador", "PNG quadrado, 256×256 px", False, "png")
SLOTS["fundos/cabecalho-especies"]["page"] = "Todas as páginas de espécies"

# o rodapé é montado em layout.js; registra o fundo dele
reg("fundos/rodape", "Textura verde do rodapé (aparece em todas as páginas)", "1600 px de largura (JPG leve)", True, "jpg")
SLOTS["fundos/rodape"]["page"] = "Rodapé de todas as páginas"
SLOTS["marca/logo-nome-branco"]["page"] = "Banner da página inicial"
SLOTS["marca/logo-horizontal-cor"]["page"] = "Cabeçalho de todas as páginas"
SLOTS["marca/logo-horizontal-branco"]["page"] = "Cabeçalho sobre a foto e rodapé"
SLOTS["marca/qrcode-pix"]["page"] = "Rodapé de todas as páginas"
SLOTS["marca/favicon"]["page"] = "Aba do navegador"

def group_of(p): return p.split("/")[0]
ordered = []
for g, _ in GROUP_TITLES:
    ordered += [s for s in SLOTS.values() if group_of(s["path"]) == g]

manifest = [dict(path=s["path"], label=s["label"], ext=s["ext"], optional=s["optional"],
                 group=group_of(s["path"]), size=s["size"], page=s["page"]) for s in ordered]
with open(os.path.join(OUT, "js", "imagens.js"), "w", encoding="utf-8") as f:
    f.write("/* Lista de todas as imagens do site (usada pela página verificar-imagens.html). Gerada automaticamente. */\n")
    f.write("window.JACB_GROUPS = " + json.dumps(dict(GROUP_TITLES), ensure_ascii=False, indent=1) + ";\n")
    f.write("window.JACB_SLOTS = " + json.dumps(manifest, ensure_ascii=False, indent=1) + ";\n")

# pastas de imagens
for g, _ in GROUP_TITLES:
    d = os.path.join(OUT, "assets", "img", g)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, ".gitkeep"), "a").close()
os.makedirs(os.path.join(OUT, "documentos"), exist_ok=True)
open(os.path.join(OUT, "documentos", ".gitkeep"), "a").close()

# guia em markdown
lines = []
lines.append("# Guia de imagens\n")
lines.append("Cada imagem do site tem **um nome fixo** e **uma pasta fixa**. Para colocar uma foto no site:\n")
lines.append("1. Exporte a imagem do Figma (ou use a original) e **comprima** (veja a seção *Como deixar as imagens leves*).")
lines.append("2. **Renomeie** o arquivo para o nome indicado abaixo — tudo em letras minúsculas, sem acento e sem espaço.")
lines.append("3. Coloque o arquivo na pasta indicada, dentro de `assets/img/`.\n")
lines.append("Pronto: não precisa mexer em código. Abra `verificar-imagens.html` no navegador para ver o que já foi colocado e o que ainda falta.\n")
lines.append("> A extensão pode ser `.jpg`, `.png` ou `.webp` — o site encontra sozinho. A tabela mostra a extensão mais comum para cada imagem.\n")
lines.append("**Legenda:** ✅ obrigatória · ⭕ opcional (se não existir, a área simplesmente some ou fica só com a cor de fundo).\n")
for g, title in GROUP_TITLES:
    items = [s for s in ordered if group_of(s["path"]) == g]
    lines.append(f"\n## {title}\n")
    lines.append("| Arquivo | O que é | Onde aparece | Tamanho sugerido | |")
    lines.append("|---|---|---|---|---|")
    for s in items:
        lines.append(f"| `assets/img/{s['path']}.{s['ext']}` | {s['label']} | {s['page']} | {s['size']} | {'⭕' if s['optional'] else '✅'} |")
lines.append("""
## Como deixar as imagens leves

O arquivo que você exportou do Figma tinha 121 MB — o site precisa de bem menos. Meta: **cada foto entre 150 KB e 500 KB**.

1. Abra **https://squoosh.app** (grátis, roda no navegador e não envia a foto para ninguém).
2. Arraste a imagem, escolha **MozJPEG** (ou WebP), qualidade **75–80** e redimensione para a largura sugerida na tabela.
3. Baixe, renomeie e coloque na pasta.

Alternativa para muitas imagens de uma vez: **https://tinypng.com** (até 20 por vez).

## Documentos (PDF)

Os botões de documentos apontam para a pasta `documentos/`. Coloque lá, com estes nomes:

| Arquivo | Botão |
|---|---|
| `documentos/termo-de-fomento-sema-df.pdf` | Termo de Fomento - SEMA DF (Avaliação Sanitária) |
| `documentos/acordo-de-cooperacao-1-2024.pdf` | Acordo de Cooperação nº1/2024 (Monitoramento) |
| `documentos/plano-de-trabalho.pdf` | Plano de Trabalho (Monitoramento) |
""")
with open(os.path.join(OUT, "GUIA-DE-IMAGENS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

# página verificadora
verif = '''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Verificar imagens — Jaguaracambé</title>
<style>
  :root{--g:#4e933b;--gd:#345628;--o:#d3581a;--bg:#fffdf8}
  *{box-sizing:border-box}
  body{margin:0;font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:#1c1b18}
  header{background:var(--gd);color:#fff;padding:24px clamp(16px,4vw,48px)}
  header h1{margin:0 0 4px;font-size:clamp(1.4rem,1rem+2vw,2rem)}
  header p{margin:0;opacity:.9;max-width:70ch}
  .bar{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #0001;padding:12px clamp(16px,4vw,48px);display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center}
  .bar strong{font-size:1.05rem}
  .meter{flex:1 1 200px;height:12px;border-radius:99px;background:#e8e4d8;overflow:hidden;min-width:140px}
  .meter i{display:block;height:100%;width:0;background:var(--g);transition:width .3s}
  label{display:flex;gap:8px;align-items:center;cursor:pointer;font-size:.95rem}
  main{padding:8px clamp(16px,4vw,48px) 64px;max-width:1200px;margin:auto}
  h2{margin:32px 0 10px;color:var(--gd);font-size:1.25rem}
  .row{display:grid;grid-template-columns:72px 1fr auto;gap:6px 14px;align-items:center;padding:10px 0;border-bottom:1px solid #0001}
  .th{width:72px;height:54px;border-radius:8px;background:#efe9d9;object-fit:cover;display:block}
  .th.none{display:grid;place-items:center;color:#a39a82;font-size:22px}
  code{font:600 .82rem ui-monospace,Menlo,monospace;word-break:break-all;color:#2d2017}
  .meta{font-size:.82rem;color:#5d5a52}
  .tag{font-weight:700;font-size:.8rem;padding:.2rem .6rem;border-radius:99px;white-space:nowrap}
  .ok{background:#e1f2dc;color:#1f5a14}.miss{background:#fde3d4;color:#9a3a08}.opt{background:#efeadb;color:#6b5b3e}
  .hide{display:none}
  @media(max-width:560px){.row{grid-template-columns:56px 1fr}.row .tag{grid-column:2;justify-self:start}.th{width:56px;height:44px}}
</style>
</head>
<body>
<header>
  <h1>Verificar imagens</h1>
  <p>Esta página mostra, uma por uma, as imagens que o site espera encontrar. Coloque os arquivos nas pastas indicadas (veja o <b>GUIA-DE-IMAGENS.md</b>) e atualize esta página.</p>
</header>
<div class="bar">
  <strong id="sum">Verificando…</strong>
  <div class="meter"><i id="bar"></i></div>
  <label><input type="checkbox" id="onlyMissing"> Mostrar só as que faltam</label>
</div>
<main id="list"></main>
<script src="js/imagens.js"></script>
<script>
(function(){
  var EXTS=["jpg","png","webp","jpeg","svg","gif","JPG","PNG","GIF"];
  var slots=window.JACB_SLOTS,groups=window.JACB_GROUPS,list=document.getElementById("list");
  var total=slots.length,done=0,found=0,reqMissing=0,reqTotal=slots.filter(function(s){return !s.optional}).length;
  var rows=[];
  Object.keys(groups).forEach(function(g){
    var h=document.createElement("h2");h.textContent=groups[g];list.appendChild(h);
    slots.filter(function(s){return s.group===g}).forEach(function(s){
      var r=document.createElement("div");r.className="row";r.dataset.state="wait";
      r.innerHTML='<div class="th none">…</div><div><code>assets/img/'+s.path+'.'+s.ext+'</code><div class="meta">'+s.label+' · <i>'+s.page+'</i><br>Sugestão: '+s.size+'</div></div><span class="tag opt">verificando</span>';
      list.appendChild(r);rows.push(r);
      probe(s,r);
    });
  });
  function probe(s,r){
    var order=[s.ext].concat(EXTS.filter(function(e){return e!==s.ext}));
    (function next(i){
      if(i>=order.length){return finish(s,r,null)}
      var im=new Image();
      im.onload=function(){finish(s,r,{ext:order[i],src:im.src})};
      im.onerror=function(){next(i+1)};
      im.src="assets/img/"+s.path+"."+order[i];
    })(0);
  }
  function finish(s,r,hit){
    done++;
    var th=r.querySelector(".th"),tag=r.querySelector(".tag");
    if(hit){
      found++;r.dataset.state="ok";
      var im=document.createElement("img");im.className="th";im.src=hit.src;im.alt="";th.replaceWith(im);
      tag.className="tag ok";tag.textContent="✔ encontrada (."+hit.ext+")";
    }else{
      r.dataset.state=s.optional?"opt":"miss";
      if(!s.optional)reqMissing++;
      th.textContent="✕";
      tag.className="tag "+(s.optional?"opt":"miss");tag.textContent=s.optional?"opcional · não colocada":"falta";
    }
    var okReq=reqTotal-reqMissing;
    document.getElementById("sum").textContent=found+" de "+total+" encontradas"+(done<total?" (verificando…)":" · obrigatórias que faltam: "+reqMissing);
    document.getElementById("bar").style.width=(found/total*100)+"%";
    apply();
  }
  function apply(){
    var only=document.getElementById("onlyMissing").checked;
    rows.forEach(function(r){r.classList.toggle("hide",only&&r.dataset.state==="ok")});
  }
  document.getElementById("onlyMissing").addEventListener("change",apply);
})();
</script>
</body>
</html>
'''
with open(os.path.join(OUT, "verificar-imagens.html"), "w", encoding="utf-8") as f:
    f.write(verif)

print("slots:", len(SLOTS), "| obrigatórias:", sum(1 for s in SLOTS.values() if not s["optional"]))
