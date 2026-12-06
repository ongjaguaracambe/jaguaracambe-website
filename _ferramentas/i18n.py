#!/usr/bin/env python3
# Gera as versões em inglês (en/) e espanhol (es/) a partir das páginas em português.
# Uso:  python3 _ferramentas/build.py   (gera o português)   e depois   python3 _ferramentas/i18n.py
# Todas as frases traduzidas ficam em _ferramentas/traducoes.json  (chave = texto em português).
import os, re, json, sys
from bs4 import BeautifulSoup, NavigableString

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get("JACB_OUT") or os.path.dirname(HERE)
PAGES = ["index", "educacao-ambiental", "sou-eu-pequi", "avaliacao-sanitaria", "monitoramento",
         "canideos", "felideos", "mefitideos", "mustelideos", "procionideos"]
LANGS = {"en": ("en", "en_US"), "es": ("es", "es_ES"), "it": ("it", "it_IT")}
INLINE = {"em", "b", "strong", "mark", "br", "i", "small", "abbr", "sup", "sub", "span"}
ATTRS = ["alt", "title", "aria-label", "content"]
T = json.load(open(os.path.join(HERE, "traducoes.json"), encoding="utf-8"))
NAMES = {  # nomes próprios que não se traduzem
    "Jaguaracambé", "JACB", "website", "html",
    # nomes da equipe (acrescente aqui quando entrar alguém novo)
    "Ana Paula Nunes", "Ane Beatriz Teixeira", "Izabelle Thayná Soares", "Jéssica Cabral", "Luiz Fernando Martins",
    "Marisa Carvalho", "Rebeca Macedo", "Wericles Ribeiro", "Ana Raquel Gomes Faria", "Antônia Kedna", "Arthur",
    "Beatriz Guimarães", "Paulo Mattos",
}
SCI = re.compile(r"^[A-Z][a-z]+ [a-z]+$")
HAS_TEXT = re.compile(r"[A-Za-zÀ-ÿ]{2}")
missing = {}

def tr(text, lang):
    """Traduz um trecho (texto ou HTML simples). Devolve None se não houver tradução."""
    k = lang
    P = {  # frases com número ou nome dentro
        "n_sp": {"en": ("{n} species", "{n} species"), "es": ("{n} especie", "{n} especies"), "it": ("{n} specie", "{n} specie")},
        "team": {"en": "JACB team member: ", "es": "Integrante del equipo JACB: ", "it": "Membro del team JACB: "},
        "partner": {"en": "Partner logo ", "es": "Logotipo de aliado ", "it": "Logo del partner "},
        "photo": {"en": "Photo: ", "es": "Foto: ", "it": "Foto: "},
        "repro": {"en": "Reproduction", "es": "Reproducción", "it": "Riproduzione"},
        "press": {"en": "Press kit", "es": "Divulgación", "it": "Materiale stampa"},
        "novid": {"en": "Video missing:", "es": "Falta el video:", "it": "Video mancante:"},
        "more": {"en": "Learn more about ", "es": "Saber más sobre ", "it": "Scopri di più su "},
        "map": {"en": "Distribution map of ", "es": "Mapa de distribución de ", "it": "Mappa di distribuzione di "},
    }
    if text in T: return T[text][k]
    m = re.match(r"^(\d+) espécies?$", text)
    if m:
        n = int(m.group(1)); one, many = P["n_sp"][k]
        return (one if n == 1 else many).format(n=n)
    m = re.match(r"^Integrante da equipe JACB: (.+)$", text)
    if m: return P["team"][k] + m.group(1)
    m = re.match(r"^Logotipo de parceiro (\d+)$", text)
    if m: return P["partner"][k] + m.group(1)
    m = re.match(r"^Foto: (.+)$", text)
    if m:
        who = m.group(1).replace("Reprodução", P["repro"][k]).replace("Divulgação", P["press"][k])
        return P["photo"][k] + who
    m = re.match(r"^Falta o vídeo:<br/>(.+)$", text)
    if m: return P["novid"][k] + "<br/>" + m.group(1)
    m = re.match(r"^Saiba mais sobre (.+)$", text)
    if m and m.group(1) in T: return P["more"][k] + T[m.group(1)][k]
    m = re.match(r"^(Mapa de distribuição de )?(.+?) \((.+)\)$", text)
    if m and m.group(2) in T:
        pre = "" if not m.group(1) else P["map"][k]
        return f"{pre}{T[m.group(2)][k]} ({m.group(3)})"
    return None

def inner(el): return "".join(str(c) for c in el.children).strip()

def attached(el):
    while el.parent is not None: el = el.parent
    return isinstance(el, BeautifulSoup)

def units(soup):
    out = []
    for el in soup.find_all(True):
        if el.name in ("script", "style", "svg", "path", "head", "html", "body"): continue
        if not any(isinstance(c, NavigableString) and c.strip() for c in el.children): continue
        if all(d.name in INLINE for d in el.find_all(True)): out.append(el)
    return out

def set_inner(el, html):
    frag = BeautifulSoup(html, "html.parser")
    el.clear()
    for c in list(frag.contents): el.append(c)

def fix_paths(soup):
    for el in soup.find_all(True):
        for a in ("src", "href", "poster", "srcset"):
            v = el.get(a)
            if v and re.match(r"^(assets|css|js|documentos)/", v): el[a] = "../" + v

def build(page, lang):
    code, loc = LANGS[lang]
    soup = BeautifulSoup(open(os.path.join(ROOT, page + ".html"), encoding="utf-8"), "html.parser")
    for el in units(soup):
        if not attached(el): continue
        k = inner(el)
        if not HAS_TEXT.search(k): continue
        if el.name == "title" or True:
            t = tr(k, lang)
            if t is None:
                if k not in NAMES and not SCI.match(k): missing.setdefault(k, set()).add(page)
                continue
            set_inner(el, t)
    # textos soltos (ex.: "Saiba mais" ao lado de um ícone)
    for s in soup.find_all(string=True):
        if s.parent is None or s.parent.name in ("script", "style", "title", "head") or isinstance(s, type(soup.contents[0])) and False: continue
        raw = str(s); k = raw.strip()
        if not k or not HAS_TEXT.search(k) or s.parent.name in ("[document]",): continue
        t = tr(k, lang)
        if t is not None and k == raw.strip() and attached(s.parent) and k in T:
            s.replace_with(raw.replace(k, t))
    # atributos
    for el in soup.find_all(True):
        for a in ATTRS:
            v = el.get(a)
            if v and HAS_TEXT.search(v):
                if a == "content" and not (el.name == "meta" and (el.get("name") == "description" or str(el.get("property", "")).startswith("og:"))): continue
                t = tr(v, lang)
                if t is not None: el[a] = t
                elif not re.match(r"^(pt_BR|#|website|width|https?://)", v) and v not in NAMES and not SCI.match(v):
                    missing.setdefault(v, set()).add(page)
    for m in soup.find_all("meta", property="og:locale"): m["content"] = loc
    base = "https://jaguaracambe.org/" + lang + "/" + ("" if page == "index" else page + ".html")
    for m in soup.find_all("meta", property="og:url"): m["content"] = base
    for m in soup.find_all("link", rel="canonical"): m["href"] = base
    soup.html["lang"] = code
    soup.html["data-root"] = "../"
    fix_paths(soup)
    outdir = os.path.join(ROOT, lang); os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, page + ".html"), "w", encoding="utf-8") as f: f.write(str(soup))

if __name__ == "__main__":
    # a página em português também recebe data-root vazio (os caminhos continuam relativos à raiz)
    for lang in LANGS:
        for p in PAGES: build(p, lang)
    print("Páginas geradas:", len(PAGES) * len(LANGS))
    if missing:
        print("\nTextos SEM tradução (confira se são nomes próprios; senão acrescente em traducoes.json):")
        for k, ps in sorted(missing.items()): print(" -", repr(k)[:110], sorted(ps)[:2])
