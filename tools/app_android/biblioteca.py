#!/usr/bin/env python3
"""Convierte el sitio publicado de Matemática Abierta (rama gh-pages) en el contenido de la app.

Uso: python3 tools/biblioteca.py SITIO SALIDA
Lee el HTML ya compilado, de modo que referencias cruzadas y numeración son las publicadas.
"""
import posixpath, subprocess, datetime, unicodedata, hashlib, json, os, re, shutil, sys, collections, io
from multiprocessing import Pool
from pathlib import Path
from urllib.parse import urljoin, urlparse, unquote, quote
from lxml import html, etree
from PIL import Image

from ejercicios import extraer, emparejar

SITIO = Path(sys.argv[1]).resolve(); SALIDA = Path(sys.argv[2]).resolve()
WEB = "https://matematicaabierta.cl/"
CAP = "libros/capitulos/"; PM = "libros/para-matematicos/"; OT = "libros/otros/"

# (id, colección, título, subtítulo, página índice, color de lomo)
LIBROS = [
 ("fpm","Para matemáticos","Fundamentos para matemáticos","Lógica, demostración y construcción de los números",PM+"fundamentos-para-matematicos.html"),
 ("cpm","Para matemáticos","Cálculo para matemáticos","De los reales a las ecuaciones diferenciales",PM+"calculo-para-matematicos.html"),
 ("apm1","Para matemáticos","Álgebra para matemáticos I","Lenguaje, aritmética y ecuaciones",PM+"algebra-para-matematicos.html"),
 ("apm2","Para matemáticos","Álgebra para matemáticos II","Álgebra lineal",PM+"algebra-para-matematicos-tomo-ii.html"),
 ("anm","Para matemáticos","Análisis real para matemáticos","De la recta a los espacios métricos",PM+"analisis-para-matematicos.html"),
 ("fispm","Para matemáticos","Física para matemáticos","Mecánica",PM+"fisica-para-matematicos.html"),
 ("mp","Preuniversitaria","Matemática preuniversitaria","",OT+"matematica-preuniversitaria/index.html"),
 ("fp","Preuniversitaria","Física preuniversitaria","",OT+"fisica-preuniversitaria/index.html"),
 ("tf","Tratados","Tratado fundacional de la teoría de funciones","",OT+"tratado-funciones/index.html"),
 ("tl","Tratados","Tratado de lógica","",OT+"tratado-de-logica/index.html"),
 ("ta","Tratados","Tratado de análisis","Volumen I",OT+"tratado-de-analisis.html"),
 ("tal","Tratados","Tratado moderno de álgebra","",OT+"tratado-de-algebra.html"),
 ("edc","Manuales y monografías","Elementos del cálculo","",OT+"elementos-del-calculo/index.html"),
 ("topos","Manuales y monografías","Topos desde cero","",OT+"topos-desde-cero.html"),
 ("cdr","Manuales y monografías","La construcción de los reales","",OT+"la-construccion-de-los-reales.html"),
 ("lda","Manuales y monografías","La demostración admirable","",OT+"la-demostracion-admirable/index.html"),
 ("hardy","Ediciones y traducciones","Curso de matemáticas puras","G. H. Hardy",OT+"curso-de-matematicas-puras/index.html"),
 ("ic","Ediciones y traducciones","Introducción al cálculo","IC2021",OT+"introduccion-al-calculo/index.html"),
 ("ladr","Ediciones y traducciones","Linear Algebra Done Right","Sheldon Axler, edición de estudio en español","libros/axler-ladr-es/index.html"),
 ("ws","Ediciones y traducciones","Geometría plana y del espacio","Wentworth y Smith",OT+"wentworth-smith-geometria/index.html"),
 ("spivak","Problemas","Calculus de Spivak, resuelto","Soluciones propias a la cuarta edición","problemas/colecciones/index.html"),
 ("prb","Problemas","Problemas sueltos","","problemas/index.html"),
 ("con","Lecturas","Conceptos","","conceptos/index.html"),
 ("res","Lecturas","Resultados y laboratorios","","teoria/resultados/index.html"),
 ("art","Lecturas","Artículos","","blog/index.html"),
 ("num","Lecturas","Arithmonomicón","","arithmonomicon/index.html"),
 ("crs","Lecturas","Cálculo I, el curso","","cursos/calculo-i/index.html"),
]

def paginas(idx, prefijos, exc=()):
    """Páginas enlazadas desde el índice, en orden, que caen bajo alguno de los prefijos."""
    raiz = html.parse(str(SITIO/idx)).getroot().xpath("//main")[0]
    vistos, L = {idx}, []
    for a in raiz.xpath(".//a[@href]"):
        p = resolver(idx, a.get("href"))[0]
        if p and p not in vistos and p.endswith(".html") and any(p.startswith(x) for x in prefijos) \
           and not any(e in p for e in exc) and (SITIO/p).exists():
            vistos.add(p); L.append(p)
    return L

def resolver(base, href):
    u = urlparse(urljoin("http://ma.invalid/"+base, href.strip()))
    if u.netloc in ("ma.invalid","matematicaabierta.cl","www.matematicaabierta.cl"):
        p = unquote(u.path.lstrip("/"))
        if p == "" or p.endswith("/"): p += "index.html"
        return p, unquote(u.fragment)
    return None, None

def _b(t): return t.encode('utf8')   # mismos bytes en Windows y en Linux: de ellos salen las huellas
def natural(p): return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", str(p))]

def unidades(bid, idx):
    g = lambda pat: [p.relative_to(SITIO).as_posix() for p in sorted(SITIO.glob(pat), key=natural)]
    if bid == "cpm":
        L = paginas(idx, [CAP]); i = L.index(CAP+"los-numeros-reales-orden-valor-absoluto-desigualdades-y-completitud.html")
        s = [p for p in g(CAP+"cpm-c01-*.html")]; s.sort(key=lambda p: ("soluciones" in p, natural(p)))
        return [idx]+L[:i+1]+s+L[i+1:]
    if bid == "ladr":
        L = paginas(idx, ["libros/axler-ladr-es/"], ("/capitulos/",)); R="libros/axler-ladr-es/"
        for c in g(R+"capitulos/*.html"):
            n = Path(c).name[:2]; L.append(c)
            for t in g(R+f"traduccion/{n}-*/*.html"):
                L.append(t); s = R+f"soluciones/{n}-capitulo-{int(n)}/{Path(t).name[:2]}.html"
                if (SITIO/s).exists(): L.append(s)
        return [idx]+L
    if bid == "anm":
        L = paginas(idx, [CAP+"analisis-para-matematicos"])
        cola = [p for p in L if "epilogo" in p]
        return [idx]+sorted((p for p in L if p not in cola), key=natural)+cola
    if bid == "apm2":
        L = paginas(idx, [CAP+"algebra-para-matematicos-tomo-ii"])
        caps = sorted((p for p in L if "capitulo-" in p), key=natural)
        return [idx]+[p for p in L if "convenciones" in p]+caps+[p for p in L if "bibliografia" in p]
    if bid in ("fpm","apm1","fispm","ta","tal","topos"):
        exc = ("algebra-para-matematicos-tomo-ii","-bibliografia") if bid=="apm1" else ()
        L = paginas(idx, [CAP, OT+"tratado-de-analisis-"] if bid=="ta" else [CAP], exc)
        L.sort(key=lambda p: "glosario" in p)
        return [idx]+L
    if bid == "cdr": return [idx]+paginas(idx, [OT+"cdr/"])
    if bid == "spivak":
        R="problemas/colecciones/spivak-calculus/"
        return g(R+"capitulo-*.html")+[R+"auditoria.html"]
    if bid == "prb": return [p for p in g("problemas/*.html") if not p.endswith("index.html")]
    if bid == "con": return [p for p in paginas(idx, ["conceptos/"])]
    if bid == "res": return [p for p in g("teoria/resultados/*.html") if not p.endswith("index.html")]+g("teoria/metodos/*.html")
    if bid == "art":
        L = paginas(idx, ["blog/"]); return L+[p for p in g("blog/*.html") if p not in L and not p.endswith("index.html")]
    if bid == "crs": return [idx]+["cursos/fundamentos/index.html","cursos/algebra-geometria-analitica/index.html"]
    if idx.endswith("/index.html"): return [idx]+paginas(idx, [os.path.dirname(idx)+"/"])
    return [idx]+paginas(idx, [idx[:-5], CAP+Path(idx).stem])

# --------------------------------------------------------------------------- limpieza
CLASES = {"theorem","definition","proposition","corollary","lemma","example","exercise","proof","solution","remark",
 "callout","callout-note","callout-important","callout-warning","callout-tip","callout-caution","lead","description",
 "ma-definicion","ma-intuicion","ma-error","ma-metodo","ma-observacion","ma-comprobacion","axler-definicion",
 "axler-teorema","axler-recuadro","axler-edicion","theorem-title","proof-title","footnote-ref","footnote-back",
 "footnotes","csl-entry","text","anm-solution","apm-anchor","header-section-number","tf-table","smallcaps","num"}
FUERA = ("spivak-nav","tf-navigation","quarto-page-breadcrumbs","quarto-title-breadcrumbs","callout-btn-toggle",
 "callout-icon-container","screen-reader-only","quarto-appendix-heading","ma-lesson-kicker","quarto-listing-category")
BLOQUES = {"p","h2","h3","h4","h5","h6","li","figure","table","pre","dt","dd","summary"}

def tcls(e): return (e.get("class") or "").split()
def texto(e): return re.sub(r"\s+"," ", "".join(e.itertext())).strip()
def quitar(e):
    p = e.getparent()
    if p is None: return
    t = e.tail or ""; a = e.getprevious()
    if a is not None: a.tail = (a.tail or "")+t
    else: p.text = (p.text or "")+t
    p.remove(e)

# Erratas de TeX del original que impiden componer la fórmula; se corrigen aquí y se informan.
ERRATAS = {r"\varphia,b\subseteq": r"\varphi([a,b])\subseteq", r"&a\leq x<c,\1,&c": r"&a\leq x<c,\\1,&c"}

def tex(e):
    s = "".join(e.itertext()).strip()
    for a,b in ERRATAS.items(): s = s.replace(a,b)
    s = re.sub(r"^\\[\(\[]|\\[\)\]]$","",s).strip()
    return s

def limpiar(pag, mapa, recursos, avisos):
    raiz = html.parse(str(SITIO/pag)).getroot()
    m = raiz.xpath('//main[@id="quarto-document-content"]') or raiz.xpath("//main")
    m = m[0]
    tit = m.xpath('.//header//h1|.//h1')
    h1 = tit[0] if tit else None
    if h1 is not None:
        for s in h1.xpath('.//span[contains(@class,"math")]'):
            s.text = "\\("+tex(s)+"\\)"
            for c in list(s): s.remove(c)
    titulo = texto(h1) if h1 is not None else pag
    sub = m.xpath('.//p[contains(@class,"subtitle")]'); sub = texto(sub[0]) if sub else ""
    for e in m.xpath('.//header[@id="title-block-header"]|.//script|.//style|.//meta|.//link|.//nav|.//comment()|.//button[not(ancestor::iframe)]'):
        quitar(e)
    for e in m.xpath('.//section[@id="quarto-reuse" or @id="quarto-citation" or @id="quarto-copyright" or @id="quarto-bibliography-x"]'): quitar(e)
    for e in list(m.iter()):
        if isinstance(e.tag,str) and any(c in FUERA for c in tcls(e)): quitar(e)
    # h1 repetido al comienzo del cuerpo
    for h in m.xpath(".//h1"):
        if texto(h)[-40:]==titulo[-40:] or h is h1: quitar(h)
        else: h.tag="h2"
    # barras de navegación hechas de enlaces
    for p in m.xpath(".//p|.//div[not(.//div) and not(.//p)]"):
        t = texto(p)
        if ("←" in t or "→" in t) and len(t)<260 and p.xpath(".//a") and not p.xpath('.//span[contains(@class,"math")]'):
            if len(re.sub(r"[\s·|←→—–-]","", "".join(p.xpath("text()"))))<4: quitar(p)
    for p in m.xpath(".//p[a]"):
        if re.match(r"^(← )?Índice d",texto(p)) and len(re.sub(r"[\s·|.;,←→]","","".join(p.xpath("text()"))))<3: quitar(p)
    # matemáticas
    for s in m.xpath('.//span[contains(concat(" ",@class," ")," math ")]'):
        d = "display" in tcls(s); t = tex(s)
        for c in list(s): s.remove(c)
        s.attrib.clear(); s.tag = "x-d" if d else "x-m"; s.text = t
    # picture -> img
    for p in m.xpath(".//picture"):
        im = p.xpath(".//img")
        if im: im[0].tail=p.tail; p.getparent().replace(p, im[0])
    for f in m.xpath(".//iframe"):
        src = f.get("src") or ""; p,_ = resolver(pag, src)
        t = f.get("title") or "Laboratorio"
        if p and (SITIO/p).exists():
            recursos.add(("lab",p)); n = etree.Element("iframe"); n.set("src","lab/"+quote(p)); n.set("title",t); n.set("loading","lazy")
        else:
            n = etree.Element("a"); n.set("href",re.sub(r"youtube-nocookie\.com/embed/","youtube.com/watch?v=",src)); n.text="Ver el video: "+t
        n.tail=f.tail; f.getparent().replace(f,n)
    for im in m.xpath(".//img"):
        p,_ = resolver(pag, im.get("src") or ""); alt = im.get("alt") or ""
        im.attrib.clear()
        if alt: im.set("alt",alt)
        if p and (SITIO/p).exists(): recursos.add(("img",p)); im.set("src","IMG:"+p)
        else: avisos.append(f"{pag}: falta imagen {p}")
    # callouts
    for c in m.xpath('.//div[contains(concat(" ",@class," ")," callout ")]'):
        h = c.xpath('.//div[contains(@class,"callout-title-container")]')
        b = c.xpath('.//div[contains(@class,"callout-body")][not(contains(@class,"callout-body-container"))]') or c.xpath('.//div[contains(@class,"callout-body-container")]')
        if not b: continue
        b = b[0]; n = etree.Element("div"); n.set("class"," ".join(x for x in tcls(c) if x in CLASES))
        if c.get("id"): n.set("id",c.get("id"))
        if h: h[0].tag="p"; h[0].attrib.clear(); h[0].set("class","ct"); h[0].tail=None; n.append(h[0])
        for ch in list(b): n.append(ch)
        n.tail=c.tail; c.getparent().replace(c,n)
    # enlaces
    for a in m.xpath(".//a"):
        h = a.get("href"); i = a.get("id")
        if h:
            if "lightbox" in tcls(a):
                a.tag="span"; a.attrib.clear(); continue
            if h.startswith("#"): a.set("href","#"+unquote(h[1:]))
            else:
                p,frag = resolver(pag,h)
                if p is None: a.set("href",h)
                elif p==pag and not frag: a.attrib.pop("href")
                elif p==pag: a.set("href","#"+frag)
                else:
                    p = mapa["alias"].get(p,p)
                    if p in mapa["u"]: a.set("href","u:"+mapa["u"][p]+("#"+frag if frag else ""))
                    elif p.startswith(("assets/labs/","teoria/resultados/interactive/")) and p.endswith(".html") and (SITIO/p).exists():
                        recursos.add(("lab",p)); a.set("href","lab:"+quote(p))
                    else: a.set("href",WEB+quote(p)+("#"+frag if frag else ""))
    # atributos
    for e in m.iter():
        if not isinstance(e.tag,str): continue
        if e.tag in ("x-m","x-d","svg") or any(x.tag=="svg" for x in e.iterancestors()): continue
        st = e.get("style") or ""; al = re.search(r"text-align:\s*(center|right)",st)
        keep = {k:v for k,v in e.attrib.items() if k in("id","href","src","alt","colspan","rowspan","start","type","title","open","loading")}
        k = [c for c in tcls(e) if c in CLASES]
        if e.tag=="ol" and keep.get("type")=="1": del keep["type"]
        e.attrib.clear()
        for a,v in keep.items(): e.set(a,v)
        if k: e.set("class"," ".join(k))
        if al: e.set("align",al.group(1))
    # envoltorios sin función
    for e in list(m.iter("div","span","section","article","main")):
        if e is m or e.getparent() is None or e.attrib: continue
        if e.tag=="span" or e.tag in("div","section","article"): e.drop_tag() if hasattr(e,"drop_tag") else None
    for s in m.xpath(".//section"):       # el id de la sección pasa a su título
        h = s[0] if len(s) and isinstance(s[0].tag,str) and re.match(r"h\d",s[0].tag) else None
        if h is not None and s.get("id") and not h.get("id"): h.set("id",s.get("id")); s.attrib.pop("id")
        if not s.attrib: s.drop_tag()
    for p in m.xpath(".//p"):
        if not texto(p) and not len(p): quitar(p)
    # huella estable de cada bloque: sobrevive a reordenamientos y a cambios en otros párrafos
    n = collections.Counter()
    for e in m.iter():
        if e.tag in BLOQUES and not (e.tag=="li" and e.find("p") is not None):
            t = texto(e) or "".join(x.get("src","") for x in e.iter("img"))
            k = hashlib.sha1(t.encode()).hexdigest()[:7]; n[k]+=1
            e.set("data-b", k if n[k]==1 else f"{k}-{n[k]}")
    return m, titulo, sub

def juntar(s):
    """La puntuación (y sufijos como «-ésimo») viaja pegada a su fórmula al cortar línea."""
    return re.sub(r"(<x-m>[^<]*</x-m>)([.,;:)\]»”?!…]+|-[a-záéíóú]+)",r'\1<i class="z">\2</i>',s)

def serializar(m):
    s = (m.text or "") + "".join(etree.tostring(c, encoding="unicode", method="html") for c in m)
    s = re.sub(r"\n\s*\n+","\n",s)
    return juntar(s.strip())

def buscador(m):
    """Trozos de búsqueda: (ancla, título de sección, texto); las fórmulas quedan entre \\( \\)."""
    out=[]; cab=["","",""]; buf=[]
    def cierra():
        if buf: out.append([cab[0],cab[1]," ".join(buf)]); buf.clear()
    def plano(e):
        r=e.text or ""
        for c in e:
            if c.tag in("x-m","x-d"): r+=" \\("+(c.text or "")+"\\) "
            elif isinstance(c.tag,str) and c.tag!="iframe": r+=plano(c)
            r+=c.tail or ""
        return r
    for e in m.iter():
        if e.tag in BLOQUES and e.get("data-b") and not any(a.get("data-b") for a in e.iterancestors()):
            t=re.sub(r"\s+"," ",plano(e)).strip()
            if re.match(r"h\d",e.tag): cierra(); cab[0]=e.get("data-b"); cab[1]=t
            elif t:
                if sum(map(len,buf))>700: cierra(); cab[0]=e.get("data-b")
                if not buf and not cab[0]: cab[0]=e.get("data-b")
                buf.append(t)
    cierra(); return out

def plegar(t):
    t=re.sub(r"\\\(.*?\\\)"," ",t,flags=re.S)
    t=unicodedata.normalize("NFD",t.lower()); t="".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+"," ",t).strip()

def trabajo(a):
    bid,pag,mapa = a
    rec=set(); av=[]
    m,tit,sub = limpiar(pag,mapa,rec,av)
    ex = extraer(m,bid,pag)
    idx = buscador(m)
    f=[(x.tag=="x-d",x.text or "") for x in m.iter("x-m","x-d")]
    toc=[[int(h.tag[1]),h.get("data-b"),re.sub(r"\s+"," ","".join(("\\("+t.text+"\\)"+(t.tail or "")) if t.tag=="x-m" else (t.text or "")+(t.tail or "") if t is not h else (t.text or "") for t in h.iter())).strip()] for h in m.iter("h2","h3")]
    return bid,pag,tit,sub,serializar(m),toc,ex,idx,rec,av,f

def imagen(p):
    src=SITIO/p; h=hashlib.sha1(src.read_bytes()).hexdigest()[:12]; ext=src.suffix.lower()
    if ext==".svg":
        s=src.read_text(encoding="utf8",errors="replace"); w=hh=0
        vb=re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)',s)
        if vb: w,hh=float(vb[3]),float(vb[4])
        s=re.sub(r"<!--.*?-->","",s,flags=re.S); s=re.sub(r"<metadata>.*?</metadata>","",s,flags=re.S)
        (SALIDA/"m"/f"{h}.svg").write_bytes(_b(s)); return p,f"m/{h}.svg",w,hh
    im=Image.open(src); w,hh=im.size
    if ext==".png":
        b=io.BytesIO()
        try: im.save(b,"WEBP",lossless=True,method=4)
        except OSError: print("PNG dañado en el sitio:",p,flush=True)
        if 0<b.tell()<src.stat().st_size: (SALIDA/"m"/f"{h}.webp").write_bytes(b.getvalue()); return p,f"m/{h}.webp",w,hh
    shutil.copyfile(src,SALIDA/"m"/f"{h}{ext}"); return p,f"m/{h}{ext}",w,hh

def descubrir():
    """Libros nuevos: los que enlaza la biblioteca del sitio y todavía no figuran en LIBROS."""
    m=html.parse(str(SITIO/"libros/index.html")).getroot().xpath("//main")[0]; ya={l[4] for l in LIBROS}
    for a in m.xpath(".//a[@href]"):
        p=resolver("libros/index.html",a.get("href"))[0]
        if not p or p in ya or not p.startswith("libros/") or p in {f"libros/{x}index.html" for x in ("","capitulos/","tratados/","para-matematicos/","otros/")} or not (SITIO/p).exists(): continue
        if "<main" not in (SITIO/p).read_text(encoding="utf8"): continue
        base=Path(p).parent.name if p.endswith("/index.html") else Path(p).stem
        t=html.parse(str(SITIO/p)).getroot().xpath("//main//h1"); ya.add(p)
        LIBROS.append(("n-"+base,"Libros nuevos",texto(t[0]) if t else base,"",p)); print("libro nuevo:",p)

def momento_sitio():
    r=subprocess.run(["git","-C",str(SITIO),"log","-1","--format=%ct"],capture_output=True,text=True).stdout.strip()
    return int(r) if r else int(datetime.datetime.now().timestamp())

def fecha_sitio():
    r=subprocess.run(["git","-C",str(SITIO),"log","-1","--format=%cs"],capture_output=True,text=True).stdout.strip()
    return r or datetime.date.today().isoformat()

def main():
    sys.stdout.reconfigure(encoding="utf8")
    shutil.rmtree(SALIDA,ignore_errors=True)
    for d in ("u","x","s","m","lab"): (SALIDA/d).mkdir(parents=True)
    mapa={"u":{},"alias":{}}; plan=[]; descubrir(); momento=momento_sitio()
    for bid,col,t,s,idx in LIBROS:
        us=unidades(bid,idx)
        for p in us:
            if p in mapa["u"] or "<main" not in (SITIO/p).read_text(encoding="utf8"): continue
            u=bid+"/"+(re.sub(r"\.html$","",os.path.basename(p)) if os.path.basename(p)!="index.html" else ("indice" if bid!="crs" else p.split("/")[1]))
            if bid=="ladr" and "/soluciones/" in p: u="ladr/sol-"+Path(p).stem
            for largo in ("analisis-para-matematicos-","algebra-para-matematicos-tomo-ii-","algebra-para-matematicos-","fisica-para-matematicos-","fundamentos-para-matematicos-","tratado-de-analisis-","tratado-de-algebra-"):
                if u.startswith(bid+"/"+largo): u=bid+"/"+u[len(bid)+1+len(largo):]; break
            assert u not in mapa["u"].values(),u
            mapa["u"][p]=u; plan.append((bid,p))
    # páginas auxiliares de Análisis: su contenido ya está dentro del capítulo
    for p in SITIO.glob(CAP+"analisis-para-matematicos-capitulo-*.html"):
        r=p.relative_to(SITIO).as_posix(); b=re.sub(r"-(ejercicios|soluciones|microcontroles)\.html$",".html",r)
        if b!=r: mapa["alias"][r]=b
    with Pool(2) as pool:
        R=pool.map(trabajo,[(b,p,mapa) for b,p in plan],chunksize=8)
        rec=set().union(*(r[8] for r in R))
        imgs={a:(b,w,h) for a,b,w,h in pool.imap_unordered(imagen,sorted(p for k,p in rec if k=="img"),chunksize=16)}
    def ponimg(s):
        def f(mm):
            b,w,h=imgs[html.fromstring("<p>"+mm[1]+"</p>").text]; return f'src="{b}"'+(f' width="{round(w)}" height="{round(h)}"' if w and h else "")
        return re.sub(r'src="IMG:([^"]+)"',f,s)
    for k,p in rec:
        if k!="lab": continue
        d=SITIO/os.path.dirname(p)
        for q in {p}|{posixpath.normpath(os.path.dirname(p)+"/"+x) for x in re.findall(r'(?:src|href)="([^"#:]+)"',(SITIO/p).read_text(encoding="utf8"))}:
            if (SITIO/q).is_file(): (SALIDA/"lab"/q).parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(SITIO/q,SALIDA/"lab"/q)
    porlibro=collections.defaultdict(list); formulas=collections.Counter(); avisos=[]; informe={}
    for r in R: porlibro[r[0]].append(r)
    cat=[]; tot=0
    for bid,col,t,s,idx in LIBROS:
        us=[]; busca=[]; exs=[]
        for _,p,tit,sub,h,toc,ex,ix,_,av,f in porlibro[bid]:
            u=mapa["u"][p]; avisos+=av
            for x in f: formulas[x]+=1
            dst=SALIDA/"u"/(u+".html"); dst.parent.mkdir(exist_ok=True); dst.write_bytes(_b(ponimg(h)))
            n=len(us); us.append({"id":u,"t":"Presentación" if u.endswith("/indice") and bid not in("ws",) else tit,"s":sub,"n":len(re.sub(r"<[^>]+>","",h)),"toc":toc})
            busca+=[[n,*x] for x in ix]; exs.append((u,ex))
        E,inf=emparejar(bid,exs,{u["id"]:u["t"] for u in us}); informe[bid]=inf
        for e in E:
            if bid=="spivak": e["st"]=re.sub(r"^(<p>\s*)([a-záéíóúñ])",lambda q:q[1]+q[2].upper(),e["st"])
            e["st"]=juntar(ponimg(e["st"])); e["sol"]=[juntar(ponimg(x)) for x in e["sol"]]; e["pistas"]=[ponimg(x) for x in e["pistas"]]
        nx=collections.Counter(e["u"] for e in E)
        for u in us: u["x"]=nx[u["id"]]
        if E: (SALIDA/"x"/(bid+".json")).write_bytes(_b(json.dumps(E,ensure_ascii=False,separators=(",",":"))))
        (SALIDA/"s"/(bid+".json")).write_bytes(_b(json.dumps(busca,ensure_ascii=False,separators=(",",":"))))
        (SALIDA/"s"/(bid+".txt")).write_bytes(_b("\n".join(plegar(tl["t"]+" "+x[2]+" "+x[3]) for x in busca for tl in (us[x[0]],))))
        cat.append({"id":bid,"c":col,"t":t,"s":s,"u":us,"x":len(E)}); tot+=len(E)
    ver=hashlib.sha1(json.dumps(cat).encode()).hexdigest()[:8]
    (SALIDA/"biblioteca.json").write_bytes(_b(json.dumps({"v":ver,"n":momento,"f":fecha_sitio(),"libros":cat},ensure_ascii=False,separators=(",",":"))))
    # índice de huellas: con él la app sabe qué archivos cambiaron
    arch={p.relative_to(SALIDA).as_posix():hashlib.sha1(p.read_bytes()).hexdigest() for p in sorted(SALIDA.rglob("*")) if p.is_file()}
    (SALIDA/"indice.json").write_bytes(_b(json.dumps({"formato":1,"n":momento,"archivos":arch},separators=(",",":"))))
    trab=Path(__file__).resolve().parent.parent/"informe"; trab.mkdir(exist_ok=True)
    (trab/"formulas.json").write_bytes(_b(json.dumps([[d,t,c] for (d,t),c in formulas.items()],ensure_ascii=False)))
    (trab/"ejercicios.json").write_bytes(_b(json.dumps(informe,ensure_ascii=False,indent=1))); (trab/"avisos.txt").write_bytes(_b("\n".join(avisos)))
    print("unidades",len(R),"imágenes",len(imgs),"fórmulas",sum(formulas.values()),"distintas",len(formulas),"ejercicios",tot,"avisos",len(avisos))
    for b,i in informe.items(): print(f"{b:7} ejercicios {i['total']:5} con solución {i['con']:5}  soluciones huérfanas {len(i['huerfanas'])}")
if __name__=="__main__": main()
