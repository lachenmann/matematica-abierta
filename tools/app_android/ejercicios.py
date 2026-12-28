"""Reconoce ejercicios y soluciones en un capítulo ya limpio y los empareja.

Los libros usan convenciones distintas (títulos numerados, párrafos «1.», listas,
bloques con identificador, soluciones plegadas o en otra página); todas se reducen a
una misma lectura lineal: se abre un ítem, se decide si es enunciado o solución y se
acumulan sus bloques.
"""
import copy, re
from lxml import etree

K = r"((?:[A-Z]{1,2}[.\-]?)?\d+(?:[.\-]\d+)*(?:-?[A-Z](?![a-z]))?)"
RE_SOL = re.compile(r"^(?:\[SOL\]\s*(?:Ejercicio|Problema)|Soluci[oó]n(?: del (?:ejercicio|problema))?)\s+(?:guiada\s+)?"+K+r"\s*\**\s*[.:·—–\-]?\s*(.*)$",re.S)
RE_EJ = re.compile(r"^(Apéndice,?\s+)?(?:Ejercicio|Problema(?: resuelto| de práctica)?)\s+"+K+r"\s*\**\s*[.:·—–\-]?\s*(.*)$",re.S)
RE_NUM = re.compile(r"^"+K+r"\s*\**\s*(?:[.:)]|$)\s*(.*)$",re.S)
RE_ZS = re.compile(r"^(?:[A-Z]?\d*[\d.]*\.?\s+|[A-Z]\.\s+|M\d+\S*\s+)?(?:Soluciones|Solucionario|Respuestas|Orientaciones|Indicaciones|Laboratorio[^—]*soluciones)\b",re.I)
RE_ZE = re.compile(r"^(?:[A-Z]?\d*[\d.]*\.?\s+|[A-Z]\.\s+|M\d+\S*\s+)?(?:Ejercicios|Problemas|Taller de problemas|Banco de)\b",re.I)
RE_FUERA = re.compile(r"^(?:Observaci|Lecturas|Notas|Referencias|Bibliograf|Diagnóstico de salida|Cierre|Herramientas|Qué |Antes de|Figura )",re.I)

def texto(e): return re.sub(r"\s+"," ","".join(e.itertext())).strip()
def marcado(e):
    """Texto con las fórmulas delimitadas, para títulos."""
    r=e.text or ""
    for c in e: r+=("\\("+(c.text or "")+"\\)" if c.tag=="x-m" else marcado(c))+(c.tail or "")
    return re.sub(r"\s+"," ",r).strip()
def norma(k):
    k=k.replace("-",".") if re.match(r"^\d+-\d+$",k) else k
    return ".".join(re.sub(r"^([A-Z]*)\.?0+(?=\d)",r"\1",x) for x in k.split("."))
def fuerte(p):
    """Primer <strong> si abre el párrafo (se ignoran anclas vacías)."""
    if p.tag!="p" or (p.text or "").strip(): return None
    for c in p:
        if c.tag=="span" and not texto(c) and not (c.tail or "").strip(): continue
        return c if c.tag in("strong","b") else None
def html(e):
    e=copy.deepcopy(e); e.tail=None
    for x in e.iter():
        if isinstance(x.tag,str): x.attrib.pop("data-b",None); x.attrib.pop("id",None)
    return re.sub(r"\s+\n","\n",etree.tostring(e,encoding="unicode",method="html")).strip()
def sin_marca(p,s):
    """Quita del párrafo la etiqueta inicial («1.», «Ejercicio A1.», «Solución.»)."""
    p=copy.deepcopy(p); i=[c for c in p if c.tag in("strong","b")][0]; resto=s
    if resto:
        i.text=resto
        for c in list(i): i.remove(c)
    else:
        t=(i.tail or "").lstrip(" .:"); a=i.getprevious()
        if a is not None: a.tail=t
        else: p.text=t
        p.remove(i)
    return p

class Item:
    def __init__(s,tipo,key,tit="",nivel=9,zona="",ref=""): s.tipo,s.key,s.tit,s.nivel,s.zona,s.ref=tipo,norma(key),tit.strip(" .·—–"),nivel,zona,ref; s.b=[]; s.sol=[]; s.pis=[]; s.modo="b"; s.ancla=""
    def add(s,x):
        if x: getattr(s,s.modo).append(x)

def linea(m):
    for e in m:
        if not isinstance(e.tag,str): continue
        if e.tag in("section","div","article","main") and not (set((e.get("class")or"").split())&{"exercise","solution","callout","theorem","definition","proposition","corollary","lemma","example","tf-table"}):
            yield from linea(e)
        else: yield e

def extraer(m,bid,pag):
    if bid=="prb": return pagina_problema(m)
    I=[]; cur=None; zona=None; zn=9; ztit=""; lista=False; grupo=""
    pagsol=bool(re.search(r"soluciones",pag)); pagej="ejercicios" in pag
    if pagsol: zona,zn="S",1
    if pagej: zona,zn="E",1
    def nuevo(*a,**k):
        nonlocal cur; cur=Item(*a,**k); I.append(cur); return cur
    for e in linea(m):
        c=(e.get("class") or "").split()
        if re.match(r"h\d$",e.tag):
            n=int(e.tag[1]); t=marcado(e); q=RE_SOL.match(t); j=RE_EJ.match(t); lista=False
            if q: nuevo("S",q[1],q[2],n); cur.ancla=e.get("data-b"); continue
            if j:
                res="resuelto" in t[:18]
                if bid=="mp" and t.startswith("Problema"): cur=None; continue
                k=("Ap" if j[1] else "R" if res else "")+j[2]
                ref=re.search(r"SPV4-\S+",t); tt=re.sub(r"\(?\bSPV4-\S+|\(\s*\)","",j[3])
                nuevo("S" if zona=="S" else "E",k,tt,n,grupo,ref[0] if ref else ""); cur.ancla=e.get("data-b"); continue
            if cur and re.match(r"^(Soluci[oó]n|Respuesta|Demostración completa)\b",t) and not RE_ZS.match(t) and cur.tipo=="E": cur.modo="sol"; continue
            if cur and n>cur.nivel and re.match(r"^(Problema|Enunciado)\.?$",t): cur.modo="b"; continue
            if cur and n>cur.nivel and re.match(r"^(Pista|Indicación|Sugerencia)",t): cur.modo="pis"; continue
            if bid=="apm1" and zona is None and n==2 and re.match(r"^A\.\s",t): zona,zn,grupo,cur="E",2,t,None; continue
            if zona and n<=zn and re.match(r"^[A-Z]\.\s",t) and not RE_ZS.match(t): cur=None; grupo=t; continue
            if RE_ZS.match(t) or RE_ZE.match(t):
                s=bool(RE_ZS.match(t)) and not RE_ZE.match(t); g=RE_ZE.match(t)
                if zona is None or n<=zn or s!=(zona=="S"): zona,zn="S" if s else "E",n
                cur=None; grupo=t; continue
            z=RE_NUM.match(t)
            if zona and z and n>zn and not (cur and n>cur.nivel): nuevo(zona,z[1],z[2],n,grupo); cur.ancla=e.get("data-b"); continue
            if zona and z and n==zn and bid=="topos" and zona=="S" and "." not in z[1]: nuevo("S",z[1],z[2],n); continue
            if cur and n>cur.nivel and cur.nivel<9 and not RE_FUERA.match(t):
                h=copy.deepcopy(e); h.tag="h4"; cur.add(html(h)); continue
            cur=None
            if n<=zn: zona=None; zn=9
            elif zona: grupo=t
            continue
        if "exercise" in c or "solution" in c:
            s="solution" in c; kid=re.search(r"(\d{3,})$",e.get("id") or ""); et=""; bl=[]
            for p in e:
                st=fuerte(p) if isinstance(p.tag,str) else None
                if p.tag=="p" and re.match(r"^(Ejercicio|Solución) [\d.]+\.?$",texto(p)): continue
                if st is not None and re.match(r"^(Ejercicio|Solución) [A-Z]\d+",texto(st)):
                    q=re.match(r"^(?:Ejercicio|Solución) ([A-Z]\d+)\.?\s*(.*)$",marcado(st)); et=q[1]; tit=q[2]; p=sin_marca(p,"")
                    it_t=tit
                    if not texto(p): bl_t=it_t; e.set("title",it_t); continue
                    e.set("title",it_t)
                bl.append(html(p))
            x=Item("S" if s else "E",et or (kid[1] if kid else "?"),e.get("title") or "",9,grupo); e.attrib.pop("title",None)
            if kid: x.kid=kid[1]
            x.b=bl; x.ancla=(e.xpath(".//@data-b") or [""])[0]; I.append(x); cur=None; continue
        if e.tag=="details" and "anm-solution" in c:
            if cur:
                cur.sol+= [html(x) for x in e if x.tag!="summary"]
                if not cur.sol: cur.modo="sol"; cur.nivel=3   # solución publicada fuera del plegable
            continue
        st=fuerte(e)
        if cur and cur.tipo=="E" and cur.modo=="b" and e.tag=="p" and re.match(r"^(Resolución|Solución)( \([^)]*\))?\s*[.:]",texto(e)):
            cur.modo="sol"; cur.tipo="E"; e=copy.deepcopy(e); cur.add(re.sub(r"^(<p>\s*(?:<\w+>)*)(?:Resolución|Solución)(?: \([^)]*\))?\s*[.:]?","\\1",html(e)).replace("<strong></strong>","").replace("<em></em>","")); continue
        if st is not None:
            t=marcado(st); q=RE_SOL.match(t); j=RE_EJ.match(t); z=RE_NUM.match(t)
            if cur and not cur.b and re.match(r"^(Enunciado|Problema)\.?$",t): cur.tipo="E"; cur.add(html(sin_marca(e,""))); continue
            if cur and cur.tipo=="E" and re.match(r"^(Soluci[oó]n|Resolución|Respuesta)( [a-zé ]+)?[.:]?$",t): cur.modo="sol"; cur.add(html(sin_marca(e,""))); continue
            if cur and re.match(r"^(Pista|Indicación|Sugerencia)[.:]?$",t): m0=cur.modo; cur.modo="pis"; cur.add(html(sin_marca(e,""))); cur.modo=m0; continue
            g=q or (j if j else None)
            if g and (zona or q) and not(cur and cur.nivel<9 and not q):
                k=g[1] if q else g[2]; r=g[2] if q else g[3]
                nuevo("S" if q or zona=="S" else "E",k,re.sub(r"\(?EDC-\S+?\)?\.?$","",r) if len(r)<120 else "",9,grupo); cur.ancla=e.get("data-b")
                p=sin_marca(e,""); cur.add(html(p)) if texto(p) else None; continue
            if zona and z and not(cur and cur.nivel<9):
                nuevo(zona,z[1],z[2] if len(z[2])<120 else "",9,grupo); cur.ancla=e.get("data-b"); p=sin_marca(e,z[2] if len(z[2])>=120 else ""); cur.add(html(p)) if texto(p) else None; continue
        if e.tag=="ol" and zona and not(cur and (cur.nivel<9 or not lista)) and (e.get("type") or "1")=="1":
            n0=int(e.get("start") or 1)
            if not(lista and cur and n0==1):
                for i,li in enumerate(x for x in e if x.tag=="li"):
                    nuevo(zona,str(n0+i),"",9,grupo); cur.li=True; d=copy.deepcopy(li); d.tag="div"; d.tail=None; cur.ancla=li.get("data-b") or (li.xpath(".//@data-b") or [""])[0]
                    if d.find("p") is None: d.tag="p"; cur.add(html(d))
                    else:
                        for x in d: cur.add(html(x))
                lista=True; continue
        if e.tag=="hr": continue
        if cur: cur.add(html(e))
        elif zona=="E" and e.tag=="p" and not lista: pass
    return I

def pasos(bl):
    """Une los trozos de una solución en pasos legibles: una fórmula suelta acompaña a su párrafo."""
    out=[]
    for b in bl:
        solo=re.match(r"^<p>\s*<x-d>.*</x-d>\s*</p>$",b,re.S); prev=out[-1] if out else ""
        plano=re.sub(r"<[^>]+>","",prev).rstrip()
        if out and (solo and "<x-d>" not in prev[-20:] or re.match(r"^<h4",prev) and prev.count("<")<=4 or plano.endswith((":",",")) and not solo and False): out[-1]+=b
        elif out and re.sub(r"<[^>]+>","",b).strip()[:1].islower() and len(re.sub(r"<[^>]+>","",b))<60: out[-1]+=b
        else: out.append(b)
    return out

def grupo_de(bid,u):
    if bid=="edc": return re.sub(r"-(ejercicios|soluciones)$","",u)
    if bid=="ladr":
        q=re.search(r"/(?:sol-)?(\d[a-z])",u); return "ladr/"+q[1] if q else u
    if bid=="cpm" and "/cpm-c01" in u: return "cpm/c01"
    return u

def afinar(bid,I):
    """Casos propios de una colección."""
    if bid=="spivak":
        for i in I:
            i.b=[re.sub(r"^<p>\s*(<strong>)?Referencia:?(</strong>)?:?[^.]*p+\.\s*[\d–-]+\.\s*","<p>",b) if "Problema" in b else b for b in i.b if not re.match(r"^<p>\s*(<strong>)?(Referencia|Tema)\b(?!.*Problema)",b,re.S)]
            i.b=[re.sub(r"(<strong>)?Problema[.:](</strong>)?:?\s*","",b,count=1) if n==0 or "Problema" in b[:30] else b for n,b in enumerate(i.b)]
            if not i.sol and len(i.b)>1: i.sol=i.b[1:]; i.b=i.b[:1]
    li=[i for i in I if getattr(i,"li",0) and i.tipo=="E"]
    if li and any(i.tipo=="E" and not getattr(i,"li",0) for i in I) and bid in("cpm","fpm","apm1","apm2"): I=[i for i in I if i not in li]
    return I

def pagina_problema(m):
    """Página suelta con «Enunciado», desarrollo y «Solución»."""
    st,sol,b=[],[],None
    for e in linea(m):
        if re.match(r"h\d$",e.tag):
            t=texto(e)
            if t=="Enunciado": b=st; continue
            if re.match(r"^(Conceptos|Relaci|Referenc|Procedencia|Biblioteca|Contenid|Recursos|Metadatos)",t): b=None
            elif b is not None: b=sol; h=copy.deepcopy(e); h.tag="h4"; b.append(html(h)); continue
        if b is not None and not (b is st and re.match(r"^Enunciado$",texto(e))):
            if e.tag!="hr": b.append(html(e))
    if not st: return []
    x=Item("E","1"); x.b=st; x.sol=sol; return [x]

def emparejar(bid,porunidad,titulos):
    G={}
    for u,I in porunidad:
        I=afinar(bid,I)
        for i in I: i.u=u; G.setdefault(grupo_de(bid,u),[]).append(i)
    ROT=re.compile(r"^(<p>\s*)(?:<strong>)?\(?Nivel ([A-G])\s*\)?\s*(?:—\s*([^.<]*))?[.:]\s*(?:</strong>)?\s*")
    E=[]; huer=[]; ids=set()
    for g,I in G.items():
        ej=[i for i in I if i.tipo=="E"]
        for s in (i for i in I if i.tipo=="S"):
            kid=getattr(s,"kid",None)
            cand=[x for x in ej if (kid and getattr(x,"kid",None)==kid) or (not kid and x.key==s.key)]
            libres=[x for x in cand if not x.sol] or ([x for x in ej if not x.sol and x.key.split('.')[-1]==s.key] if not cand else [])
            if libres: libres[0].sol=s.b; libres[0].tit=libres[0].tit or s.tit
            else: huer.append(f"{s.u}#{s.key}")
        for x in ej:
            st="".join(x.b)
            if len(re.sub(r"<[^>]+>|\s","",st))<12: 
                huer.append(f"{x.u}#{x.key} sin enunciado"); continue
            if not x.sol and any(y is not x and y.key==x.key and y.sol for y in ej) and bid not in("hardy",): continue
            if not x.sol:
                for n,b in enumerate(x.b):
                    c=re.search(r"<(strong|em)>\s*Solución\.?\s*</\1>\.?\s*",b)
                    if c and b.startswith("<p>") and b.endswith("</p>"):
                        x.sol=["<p>"+b[c.end():]]+x.b[n+1:]; x.b=x.b[:n]+[b[:c.start()].rstrip()+"</p>"]; break
            if x.key.startswith("R") and not x.sol: continue
            d=""; q=ROT.match(x.b[0])
            if q: d=q[2]; x.b[0]=x.b[0].replace(q[0],q[1],1); x.tit=x.tit or (q[3] or "").strip().capitalize()
            elif bid=="cpm": d=x.key[0]
            if bid=="ic": x.tit=re.sub(r"^\((repaso|editorial).*?\)$","",x.tit)
            x.tit=re.sub(r"\s*\(?EDC-\S+\)?|^—.*?—\s*","",x.tit); st="".join(x.b)
            base=x.ref or f"{x.u}#{x.key}"; i=base; n=2
            while i in ids: i=f"{base}~{n}"; n+=1
            ids.add(i)
            E.append({"id":i,"u":x.u,"k":x.key,"t":x.tit if bid!="prb" else titulos[x.u],"g":x.zona,"d":d,"b":x.ancla,"st":st,"sol":pasos(x.sol),"pistas":x.pis})
    return E,{"total":len(E),"con":sum(1 for e in E if e["sol"]),"huerfanas":huer}
