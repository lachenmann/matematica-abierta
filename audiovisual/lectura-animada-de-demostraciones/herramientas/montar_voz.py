"""Desde la carpeta del video: python3 montar_voz.py LOTE PALABRAS.json [ANTES.json]
Une las tomas de la voz de MA (LOTE/s01-0.wav, partes s04-3a, s04-3b) en narracion_cruda.wav y escribe tiempos.json.
PALABRAS.json trae {clave: [[palabra, inicio, fin], ...]}. ANTES.json, los tiempos de la voz anterior con sus 'palabras':
con él, cada frase recibe un 'mapa' que lleva los instantes escritos en escenas.py a la misma palabra de la voz nueva."""
import json,sys,difflib,re,numpy as np,soundfile as sf; sys.path.insert(0,'.')
from guion import G
L,W=sys.argv[1],json.load(open(sys.argv[2])); V={(x['seg'],x['i']):x for x in json.load(open(sys.argv[3]))} if len(sys.argv)>3 else {}
SR=24000; ENTRADA,ENTRE,TRAS_CORTA,ENTRE_BLOQUES=2.6,.5,.75,1.3
try: from ficha import SILENCIOS as Q; ENTRADA,ENTRE,TRAS_CORTA,ENTRE_BLOQUES=Q
except ImportError: pass
try: from ficha import PAUSAS          # {(bloque, frase): segundos de silencio después}
except ImportError: PAUSAS={}
n=lambda w:re.sub(r"\W","",w.lower())
def mapa(v,w,dur):
    a,b=v['palabras'],w; M=[[0,0]]
    for i,j,k in difflib.SequenceMatcher(None,[n(q[0]) for q in a],[n(q[0]) for q in b],autojunk=False).get_matching_blocks():
        for q in range(k):
            x,y=a[i+q][1],b[j+q][1]
            if x>M[-1][0]+.15 and y>M[-1][1]+.1: M.append([x,y])
    d=v['t1']-v['t0']
    while M[-1][0]>d-.15 or M[-1][1]>dur-.1: M.pop()
    return [[round(float(x),3),round(float(y),3)] for x,y in M+[[d,dur],[d+5,dur+5]]]
t=ENTRADA; P=[np.zeros(round(t*SR))]; T=[]
for seg,tipo,fr in G:
    for i,x in enumerate(fr):
        h=x.split(' | '); y=[];w=[];o=0
        for s in ('abc'[:len(h)] if len(h)>1 else ['']):
            z,sr=sf.read(f"{L}/{seg}-{i}{s}.wav"); assert sr==SR; w+=[[p,round(a+o,3)] for p,a,b in W[f"{seg}-{i}{s}"]]; y.append(z); o+=len(z)/SR
        y=np.concatenate(y); d=len(y)/SR; e=dict(seg=seg,i=i,t0=t,t1=t+d,txt=x.replace(' | ',' '),palabras=w)
        if (seg,i) in V: e['mapa']=mapa(V[seg,i],w,d)
        T.append(e); g=np.zeros(round(PAUSAS.get((seg,i),ENTRE_BLOQUES if i==len(fr)-1 else TRAS_CORTA if len(x)<35 else ENTRE)*SR)); P+=[y,g]; t+=(len(y)+len(g))/SR
P.append(np.zeros(4*SR)); sf.write('narracion_cruda.wav',np.concatenate(P),SR,subtype='PCM_16')
open('tiempos.json','w').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in T)+'\n]\n'); print(f"{len(T)} frases, {t:.1f} s")
