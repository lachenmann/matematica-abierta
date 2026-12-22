"""Desde la carpeta del video: python3 voz.py  -> narracion_cruda.wav y tiempos.json, a partir de guion.py.
Imprime lo que entiende un reconocedor de voz, para detectar malas pronunciaciones."""
import json,os,sys,numpy as np,soundfile as sf; sys.path.insert(0,'.')
from guion import G; from kokoro_onnx import Kokoro
V=os.environ.get('VOCES',os.path.expanduser('~/voces'))+'/'; SR=24000
VOZ,VEL,IDIOMA='em_alex',0.9,'es-419'
ENTRADA,ENTRE,TRAS_CORTA,ENTRE_BLOQUES=2.6,0.5,0.75,1.3   # silencios, en segundos
k=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin'); r=None
if os.path.isdir(V+'sherpa-onnx-whisper-small'):
    import sherpa_onnx as so; d=V+'sherpa-onnx-whisper-small/small-'
    r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='es',task='transcribe',num_threads=2)
def oir(y):
    if not r: return '(sin reconocedor)'
    s=r.create_stream(); s.accept_waveform(SR,y); r.decode_stream(s); return s.result.text
def recorta(y):
    i=np.where(np.abs(y)>.006)[0]; return y[max(0,i[0]-600):i[-1]+1800]
t=ENTRADA; tl=[]; P=[np.zeros(int(t*SR),'float32')]
for seg,tipo,fr in G:
    for j,x in enumerate(fr):
        y,_=k.create(x,voice=VOZ,speed=VEL,lang=IDIOMA); y=recorta(np.asarray(y,'float32'))
        g=int((ENTRE_BLOQUES if j==len(fr)-1 else TRAS_CORTA if len(x)<35 else ENTRE)*SR)
        P+=[y,np.zeros(g,'float32')]; tl.append(dict(seg=seg,i=j,t0=t,t1=t+len(y)/SR,txt=x))
        print(f"{seg}.{j} {t:.1f}s | {oir(y)}",flush=True); t+=(len(y)+g)/SR
P.append(np.zeros(4*SR,'float32')); sf.write('narracion_cruda.wav',np.concatenate(P),SR)
json.dump(tl,open('tiempos.json','w'),ensure_ascii=False,indent=1); print('duración',round(t,1))
