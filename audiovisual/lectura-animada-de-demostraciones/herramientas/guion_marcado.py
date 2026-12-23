"""Desde la carpeta del video:
  python3 guion_marcado.py          locucion.txt -> guion.py y voz/guion.json (una clave por toma)
  python3 guion_marcado.py BASE     además transcribe las tomas de BASE y escribe voz/acentos.json y voz/palabras.json

En locucion.txt, «s05 L» abre un bloque (L, lectura; E, glosa) y cada línea es una frase. « | » la parte en tomas a, b, c.
Delante de una palabra: * acento principal, ^ contraste, ~ apoyo."""
import json,re,sys,os
F={'*':'principal','^':'contraste','~':'apoyo'}; lim=lambda x:re.sub(r'[*^~]','',x); G={};M={};B=[]; os.makedirs('voz',exist_ok=True)
for l in open('locucion.txt').read().split('\n'):
    if not l.strip(): continue
    m=re.fullmatch(r'(s\d\d) ([LE])',l)
    if m: B.append((m[1],m[2],[])); continue
    s,_,fr=B[-1]; h=l.split(' | '); i=len(fr); fr.append(lim(l))
    for j,p in enumerate(h):
        k=f"{s}-{i}"+('abc'[j] if len(h)>1 else ''); G[k]=lim(p); M[k]=[(q,F[z[1]]) for q,w in enumerate(p.split()) if (z:=re.match(r'[¿¡(]*([*^~])',w))]
json.dump(G,open('voz/guion.json','w'),ensure_ascii=False,indent=1)
open('guion.py','w').write('"""(bloque, tipo, [frases]). « | » separa tomas de una misma frase."""\nG=[\n'+''.join(f'("{a}","{t}",'+json.dumps(f,ensure_ascii=False)+'),\n' for a,t,f in B)+']\n')
print(len(G),'tomas')
if len(sys.argv)>1:
    import soundfile as sf; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from alinear import alinear,nucleo
    D=sys.argv[1]; T=json.load(open(D+'/candidatos.json'))['tomas']; A={};W={}
    for k,x in G.items():
        y,_=sf.read(f'{D}/{k}.wav'); R,oido,malos=alinear(x,y); W[k]=[[w,round(float(p),3),round(float(q),3)] for w,p,q in R]; a=[]
        for i,f in M[k]:
            w=re.sub(r'\W','',R[i][0])
            try: z=nucleo(y,R[i][1],R[i][2],w)
            except Exception: z=None
            if z is None: print('  sin acento:',k,w)
            elif all(abs(z-q[1])>.22 for q in a): a.append([w,z,f])
        A[k]=dict(sha256_base=T[k]['sha256'],acentos=sorted(a,key=lambda q:q[1]),ritmo=[]); print(k,oido,malos or '',flush=True)
    json.dump(A,open('voz/acentos.json','w'),ensure_ascii=False,indent=1); json.dump(W,open('voz/palabras.json','w'),ensure_ascii=False)
