"""Desde la carpeta del video: python3 voz/marcar.py LOTE_BASE  -> voz/acentos.json y voz/palabras.json
Marcas de acento de la prosodia C: palabra (y aparición) + función. El centro se mide sobre la lectura base."""
import json,sys,soundfile as sf
sys.path.insert(0,'../../herramientas')
from alinear import alinear,nucleo,norm
P,C,A="principal","contraste","apoyo"
# palabra o palabra#n (n-ésima aparición)
M={
"s01-0":[("cuatro",A),("primera",C),("cortaduras",P)],"s01-1":[("completa",C),("mirar",A),("pasando",P)],
"s02-0":[("racionales",P),("fracciones",A),("mayor",C)],"s02-1":[("regla",P),("simple",C)],"s02-2":[("continua",C),("existe",P),("construir",A)],
"s03-0":[("subconjunto",A),("tres",P)],"s03-1":[("vacío",P),("todos",C)],"s03-2":[("menor",C),("también",P)],"s03-3":[("máximo",P),("cada",A),("existe",C)],"s03-4":[("todas",A),("reales",P)],
"s04-0":[("siguiente",A)],"s04-1":[("cada",A),("menores",P),("cortadura",C)],"s04-2":[("todo",P)],"s04-3a":[("hueco",P),("no",C)],"s04-3b":[("pequeño",C),("última",P)],
"s05-0":[],"s05-1a":[("tres",P)],"s05-1b":[("vacío",C),("todo",A),("abajo",C),("máximo",P)],"s05-2":[("dos",P),("separado",A)],
"s06-0":[("vacío",P)],"s06-1":[("menor",A),("sumar",C),("menor#2",P)],"s06-2":[("cumple",C),("pertenece",P)],"s06-3":[("cualquier",P),("simplemente",A),("cuentas",A)],
"s07-0":[("mismo",A),("trasladar",P)],"s07-1":[("izquierda",A),("juntos",C),("erre",P)],"s07-2":[("sigue",A),("izquierda",P)],"s07-3":[("concreto",C),("vacío",P)],
"s08-0":[("todo",P)],"s08-1":[("propio",C),("ningún",A),("mismo",P)],"s08-2a":[("ningún",P),("igual",A)],"s08-2b":[("fuera",C),("gris",P)],
"s09-0":[("solo",P),("propio",C)],"s09-1":[("adentro",C),("afuera",C),("verdad",P)],
"s10-0":[("abajo",P)],"s10-1":[("menor",C),("menor#2",P)],"s10-2a":[("menor",A),("menor#2",A),("menor#3",P)],"s10-2b":[("transitivo",C),("pertenece",P)],
"s11-0":[("cualquier",P),("azul",A)],"s11-1":[("todo",A),("más",C),("también",P)],"s11-2":[("nunca",P),("izquierda",A)],
"s12-0":[("máximo",P)],"s12-1":[("separa",P),("inferior",C)],"s12-2":[("elemento",A)],"s12-3":[("encontrar",A),("mayor",P)],"s12-4":[("medio",P),("suma",A),("dos",C)],
"s12-5":[("racional",P),("entre",C)],"s12-6":[("menor",P),("asterisco",A),("menor#2",C),("supera",P)],"s12-7":[("ningún",P),("máximo",C)],
"s13-0a":[("ejemplo",A),("medio",C),("diecinueve",P)],"s13-0b":[("repite",C),("treinta",P)],"s13-1":[("mitad",C),("mitad#2",P),("nunca",C)],
"s14-0":[("verlo",A)],"s14-1":[("doble",A),("exactamente",P),("vuelve",C)],"s14-2":[("otra",A),("misma",P)],"s14-3":[("siempre",P),("cerca",C)],"s14-4":[("ninguno",P),("último",C),("medio",A)],
"s15-0":[("iguales",C),("inferior",A),("primera",A),("segunda",P)],"s15-1":[("contiene",P)],"s15-2":[("todo",C),("más",P)],"s15-3":[("abajo",C),("igual#2",P)],"s15-4":[("tercera",P),("máximo",C)],"s15-5":[("fuera",C),("sola",P)],
"s16-0":[("diferencia",A),("punto",P)],"s16-1":[("último",P),("propio",C)],"s16-2":[("hueco",C),("cumplen",P)],"s16-3":[("lugar",P),("asterisco",C)],"s16-4a":[("también",C),("ningún",P)],"s16-4b":[("primera",A),("raíz",P)],
}
if __name__=="__main__":
    G=json.load(open('voz/guion.json')); assert set(M)==set(G),set(M)^set(G)
    for k,a in M.items():
        t=[norm(w) for w in G[k].split()]
        for w,_ in a:
            b,_,n=w.partition('#'); assert t.count(norm(b))>=int(n or 1),(k,w)
    L=sys.argv[1]
    c=json.load(open(L+'/candidatos.json'))["tomas"]; out={}; al={}
    for k,a in M.items():
        x,_=sf.read(f'{L}/{k}.wav'); R,oido,malos=alinear(G[k],x); al[k]=[[w,round(float(p),3),round(float(q),3)] for w,p,q in R]; m=[]
        for w,f in a:
            b,_,n=w.partition('#'); i=[j for j,r in enumerate(R) if norm(r[0])==norm(b)][int(n or 1)-1]; z=nucleo(x,R[i][1],R[i][2],b)
            if z is None: print("SIN VOZ",k,w)
            else: m.append([b,z,f])
        m.sort(key=lambda q:q[1]); out[k]={"sha256_base":c[k]["sha256"],"acentos":m,"ritmo":[]}
        print(k,f"{len(x)/24000:.2f}s",oido,"  <<",malos,flush=True)
    json.dump(out,open('voz/acentos.json','w'),ensure_ascii=False,indent=1); json.dump(al,open('voz/palabras.json','w'),ensure_ascii=False)
