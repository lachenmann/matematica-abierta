"""Localiza cada palabra del guion en una toma: faster-whisper + cotejo con el texto."""
import re,difflib,unicodedata,numpy as np,parselmouth as pm
from faster_whisper import WhisperModel
_m=None
def norm(w):
    w=unicodedata.normalize("NFD",w.lower()); w="".join(c for c in w if unicodedata.category(c)!="Mn"); w=re.sub(r"[^a-z0-9]","",w)
    return {"r":"erre","p":"pe","m":"eme","q":"cu","q":"cu","4":"cuatro","2":"dos","3":"tres","0":"cero","1":"uno","9":"nueve","19":"diecinueve","n":"eme"}.get(w,w)
def alinear(texto,x,sr=24000):
    global _m
    if _m is None: _m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=1)
    s=pm.Sound(x,sr); y=s.resample(16000).values[0].astype("float32")
    W=[w for g in _m.transcribe(y,language="es",word_timestamps=True,beam_size=5,condition_on_previous_text=False)[0] for w in g.words]
    T=texto.split(); a=[norm(w) for w in T]; b=[norm(w.word) for w in W]
    R=[None]*len(T)
    for i,j,n in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(n): R[i+k]=[W[j+k].start,W[j+k].end]
    malos=[]; i=0
    fin=len(x)/sr-.12
    while i<len(T):
        if R[i] is None:
            j=i
            while j<len(T) and R[j] is None: j+=1
            t0=R[i-1][1] if i else .08; t1=R[j][0] if j<len(T) else fin
            L=np.cumsum([0]+[len(w) for w in T[i:j]])/sum(len(w) for w in T[i:j])
            for k in range(i,j): R[k]=[t0+(t1-t0)*L[k-i],t0+(t1-t0)*L[k-i+1]]
            malos.append(" ".join(T[i:j])); i=j
        else: i+=1
    return [(w,*r) for w,r in zip(T,R)]," ".join(w.word.strip() for w in W),malos
def tonica(w):
    """Posición relativa (0-1) de la vocal tónica."""
    w=re.sub(r"[^a-záéíóúüñ]","",w.lower())
    for i,c in enumerate(w):
        if c in "áéíóú": return (i+.5)/len(w)
    u=re.sub(r"(?<=[qg])u(?=[ei])","_",w)
    N=[m.end()-1 if m[0][-1] in "aeo" else m.start() for m in re.finditer(r"[iu]?[aeo][iu]?|[iu]+",u)]
    N=[m.start()+max(range(len(m[0])),key=lambda k:m[0][k] in "aeo") for m in re.finditer(r"[iuü]?[aeo][iu]?|[iu]+",u)]
    k=-1 if (len(N)==1 or w[-1] not in "aeiouns") else -2
    return (N[k]+.5)/len(w)
def nucleo(x,t0,t1,w,sr=24000):
    s=pm.Sound(x,sr); it=s.to_intensity(75); pi=s.to_pitch(.01,62,255); f=tonica(w); d=t1-t0; c=t0+f*d; h=max(.05,min(.09,.22*d))
    for q in (h,h+.04,h+.09):
        t=[u for u in np.arange(max(.05,c-q),min(c+q,s.duration-.06),.01) if pi.get_value_at_time(u)>0]
        if t: return round(float(max(t,key=lambda u:it.get_value(u)-60*abs(u-c))),3)
