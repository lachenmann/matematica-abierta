"""Desde la carpeta del video: tiempos.json -> subtitulos.srt, con las letras habladas (erre, pe) vueltas a símbolos (r, p). Ampliar R con las cifras y fórmulas de cada guion."""
import json,re,sys; sys.path.insert(0,'.')
try: from ficha import SUBS          # [(expresión regular, símbolo), ...] propias del video; se aplican primero
except ImportError: SUBS=[]
R=[("se denota con una erre mayúscula de doble trazo","se denota ℝ"),("igual a la suma de pe y erre, dividida por dos","m = (p + r)/2"),("erre menos eme","r − m"),("cuatro punto dos","4.2"),("cuatro punto uno","4.1"),("tres punto nueve","3.9"),("tres punto diecinueve","3.19"),("erre asterisco","r*"),("erre menos uno","r − 1"),("erre más uno","r + 1"),("igual a pe más erre, partido por dos","m = (p + r)/2"),("pe más erre, partido por dos","(p + r)/2"),("diecinueve veinteavos","19/20"),("treinta y nueve cuarentavos","39/40"),("nueve décimos","9/10")]
def conv(t):
    for a,b in SUBS: t=re.sub(a,b,t)
    t=t.replace("eme, igual a la suma de pe y erre, dividida por dos","m = (p + r)/2").replace("eme, igual a pe más erre, partido por dos","m = (p + r)/2").replace("erre igual a uno","r = 1").replace("pe igual a nueve décimos","p = 9/10")
    for a,b in R: t=t.replace(a,b)
    for a,b in (("erre","r"),("pe","p"),("cu","q"),("eme","m"),("alfa","α")): t=re.sub(rf"\b{a}\b",b,t)
    return t.replace("proposición 4.2","Proposición 4.2").replace("proposición 3.","Proposición 3.").replace("definición 4.1","Definición 4.1")
f=lambda x:"%02d:%02d:%06.3f"%(x//3600,x%3600//60,x%60)
import sys; D=float(sys.argv[1]) if len(sys.argv)>1 else 0   # desplazamiento, p. ej. los 7 s de la apertura
n=1;out=[]
for x in json.load(open('tiempos.json')):
    t=conv(x['txt']); W=t.split(); k=max(1,-(-len(t)//84)); L=len(t)/k; ch=[];c=""
    for w in W:
        if c and len(c)+len(w)/2>L and len(ch)<k-1: ch.append(c);c=w
        else: c=(c+" "+w).strip()
    ch.append(c); d=x['t1']-x['t0']; a=x['t0']+D; tot=sum(map(len,ch))
    for c in ch:
        b=a+d*len(c)/tot
        if len(c)>44:
            i=min((j for j,q in enumerate(c) if q==" "),key=lambda j:abs(j-len(c)/2)); c=c[:i]+"\n"+c[i+1:]
        out.append(f"{n}\n{f(a)} --> {f(b)}\n{c}\n".replace(".",",",0)); n+=1; a=b
s="\n".join(out); s=re.sub(r"(\d\d:\d\d:\d\d)\.(\d{3})",r"\1,\2",s); open('subtitulos.srt','w').write(s); print(s)
