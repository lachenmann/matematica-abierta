from manim import *
import json, numpy as np
from math import gcd
import os
from pathlib import Path
# Identidad de Matemática Abierta, tomada de la pizarra del episodio de Bernoulli
FONDO="#0B1725";PAPEL="#F7F4E9";GRIS="#AABFD2";EJE="#65839D";TRAZO="#2A4056";MENTA="#69E6C3";ORO="#FFD078";AZUL="#90BDFF";ROSA="#FF927D"
FPS=24; config.background_color=FONDO; config.frame_rate=FPS
config.pixel_width,config.pixel_height=(640,360) if os.environ.get("Q") else (1920,1080)
AZ=AZUL;TI=PAPEL;GR=EJE;CP=ORO;CM=ROSA;CQ=MENTA      # conjunto / texto / complemento / p / m / q
AQUI=Path(__file__).resolve().parent; FU=str(Path.cwd()/"tipografias/dm-sans")+"/"   # hacer.sh las copia junto al video: LaTeX puede no leer fuera de su carpeta
T=TexTemplate(tex_compiler="xelatex",output_format=".xdv",preamble=r"""\usepackage{amsmath,amssymb}
\usepackage[no-math]{fontspec}
\setmainfont[Path=%s,Extension=.ttf,UprightFont=DMSans_400Regular,BoldFont=DMSans_700Bold,ItalicFont=DMSans_400Regular,ItalicFeatures={FakeSlant=0.2}]{DMSans_400Regular}
\newenvironment{libro}{\begin{minipage}{14.9cm}\raggedright\hyphenpenalty=10000 }{\end{minipage}}"""%FU)
YB=-1.95; HR=1.25; YF=1.2; YE=YB+HR+.38     # base y alto de la regla, altura de las fórmulas, rótulo del conjunto
# Cada video define en su ficha.py: CAPS=[(título, sección), ...], CABECERA y GLOSAS (frases sueltas de glosa dentro de un bloque L)
import sys; sys.path.insert(0,"."); from ficha import CAPS,CABECERA,GLOSAS,CONDICIONES
TL=json.load(open('tiempos.json')); TM={(x['seg'],x['i']):x for x in TL}
FIN=TL[-1]['t1']+7.5
def ini(s): return TM[(s,0)]['t0']-0.45
def tx(*s,c=TI,fs=40,**k): return Tex(*s,color=c,font_size=fs,tex_template=T,**k)
def mt(*s,c=TI,fs=44,**k): return MathTex(*s,color=c,font_size=fs,**k)
def nota(s,fs=21,c=GRIS): return Text(s,font="DM Mono",font_size=fs,color=c,disable_ligatures=True)
def base(z,y,k=0):
    'Apoya la letra k en la línea y: todos los rótulos comparten línea de base'
    return z.shift(UP*(y-z[k].get_bottom()[1]))
def lora(s):
    z=Text(s,font="Lora",font_size=37,color=PAPEL,weight=MEDIUM,disable_ligatures=True); return base(z,2.33,2 if s[0]=='¿' else 0).align_to([-6.4,0,0],LEFT)
_co={}
def fracs(b):
    if b not in _co: _co[b]=np.array([a for a in range(b) if gcd(a,b)==1]) if b>1 else np.array([0])
    return _co[b]
class Regla:
    """Los racionales como marcas de una regla; h decrece con el denominador."""
    def __init__(s,U=3.3,c=1.3,y=YB,H=HR,B0=32,corte=None,cerrado=False):
        s.U=U;s.c=c;s.y=y;s.H=H;s.B0=B0;s.corte=corte;s.cerrado=cerrado
    def x(s,v): return (v-s.c)*s.U
    def p(s,v,dy=0): return np.array([s.x(v),s.y+dy,0])
    def marcas(s,az=AZ,gr=GR,lim=7.3):
        k=np.sqrt(max(s.U/3.3,1)); B=s.B0*k; lo=s.c-lim/s.U; hi=s.c+lim/s.U; X=[];HH=[];L=[]
        for b in range(1,int(B)+1):
            h=min(1,(k/b)**.75)-(k/B)**.75
            if h<=0.004: continue
            f=fracs(b)
            for n in range(int(np.floor(lo)),int(np.floor(hi))+1):
                v=n+f/b; v=v[(v>=lo)&(v<=hi)]; X.append(v); HH.append(np.full(len(v),h))
        X=np.concatenate(X);HH=np.concatenate(HH)*s.H/(1-(1/s.B0)**.75)
        if s.corte is None: m=np.zeros(len(X),bool)
        else: m=(X<s.corte-1e-12)|(s.cerrado&(np.abs(X-s.corte)<1e-12))
        def vm(xs,hs,col):
            o=VMobject(stroke_color=col,stroke_width=2.0)
            if len(xs):
                a=np.zeros((len(xs),4,3)); a[:,:,0]=s.x(xs)[:,None]
                a[:,:,1]=s.y+hs[:,None]*np.array([0,1/3,2/3,1])[None,:]; o.points=a.reshape(-1,3)
            return o
        return VGroup(vm(X[m],HH[m],az),vm(X[~m],HH[~m],gr))
    def aro(s,v,lleno=False,col=None):
        col=col or (AZUL if lleno else PAPEL)
        return Circle(radius=.13,color=col,stroke_width=5,fill_color=col if lleno else config.background_color,fill_opacity=1).move_to(s.p(v)).set_z_index(5)
    def pto(s,v,lab,col,dy=-.45,fs=42):
        d=Dot(s.p(v),radius=.11,color=col).set_z_index(6); l=mt(lab,c=col,fs=fs); l.move_to(s.p(v,dy)).align_to(s.p(v,dy+.17),UP)
        return VGroup(d,l)
    def arco(s,a,b,col,lab=None,ang=-1.1,alto=0):
        A=ArcBetweenPoints(s.p(a,s.H+.08+alto),s.p(b,s.H+.08+alto),angle=ang,color=col,stroke_width=4); g=VGroup(A)
        if lab: g.add(mt(lab,c=col,fs=38).next_to(A,UP,buff=.08))
        return g
def anclada(x0,esc,m,f,y=YB,H=HR,B=32,az=AZ,gr=GR,corte=True,lim=7.3):
    """Marcas en r-t'/L (t' racional, L entero): racionales exactos, alineados en r (pantalla x0).
    esc = unidades de pantalla por unidad de t'. La altura pasa de la regla gruesa (t=t'/m) a la fina (t') con f en [0,1]."""
    hh=lambda b: np.where(b<=B,((1/b)**.75-(1/B)**.75)/(1-(1/B)**.75),0)*H
    X=[];Y=[];lo=(x0-lim)/esc;hi=(x0+lim)/esc
    for b in range(1,B+1):
        for n in range(int(np.floor(lo)),int(np.floor(hi))+1):
            a=n*b+fracs(b); t=a/b; k=(t>=lo)&(t<=hi); a=a[k]
            if not len(a): continue
            fino=np.full(len(a),b); grueso=fino*(m//np.gcd(np.abs(a),m))
            X.append(a/b); Y.append((1-f)*hh(grueso)+f*hh(fino))
    X=np.concatenate(X);Y=np.concatenate(Y); k=Y>.004; X=X[k];Y=Y[k]; izq=(X>1e-12) if corte else np.zeros(len(X),bool)
    def vm(k,col):
        o=VMobject(stroke_color=col,stroke_width=2.0); a=np.zeros((k.sum(),4,3)); a[:,:,0]=(x0-X[k]*esc)[:,None]
        a[:,:,1]=y+Y[k][:,None]*np.array([0,1/3,2/3,1])[None,:]; o.points=a.reshape(-1,3); return o
    return VGroup(vm(izq,az),vm(~izq,gr))
def panel(*fr,tit=None):
    """Texto del libro; cada frase se enciende al leerla."""
    t=tx(*[f+" " for f in fr],fs=30,tex_environment="libro"); t.align_to([-6.4,0,0],LEFT); t.align_to([0,1.95,0],UP)
    for q in t: q.set_opacity(.15)
    return t
def emblema(alto=.70):
    """Logotipo de la bóveda con su negro integrado en el fondo (de pizarra.py), reducido antes con Lanczos."""
    from PIL import Image
    n=round(alto*config.pixel_height/8*1.5); im=Image.open(AQUI/"recursos/logo-a-cuadrado.png").convert("RGB").resize((n,n),Image.Resampling.LANCZOS)
    c=np.asarray(im,dtype=np.float32); f=np.array([int(FONDO[i:i+2],16) for i in (1,3,5)],dtype=np.float32); p=np.clip((c[:,:,2:3]-12)/239,0,1)
    z=ImageMobject(np.clip(np.where(p>0,c+(1-p)*f,f),0,255).astype(np.uint8)); z.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bicubic"]); z.height=alto; return z.move_to([-6.046,3.49,0])
def variable(n):
    """Lo que cambia de una escena a otra: título y sección. El avance lo muestra la lista de condiciones."""
    t,p=CAPS[n-1]; return VGroup(lora(t),base(nota(p,19,ORO),3.415).align_to([5.12,0,0],RIGHT))
def modo(k):
    'Lectura (palabras del libro) o glosa (explicación añadida)'
    return base(nota({'L':'LECTURA','E':'GLOSA'}[k],19,PAPEL if k=='L' else MENTA),3.415).align_to([5.38,0,0],LEFT)
def cabecera():
    h=nota(CABECERA,19,PAPEL); base(h,3.415).align_to([-5.41,0,0],LEFT)
    return Group(emblema(),Line([-5.68,3.32,0],[-5.68,3.65,0],color=EJE,stroke_width=1.6),h,Line([-6.42,3.065,0],[6.42,3.065,0],color=TRAZO,stroke_width=2))
IT=CONDICIONES
def lista(nombre=r"r^{\ast}",est="----"):
    g=VGroup()
    for k,(n,t) in enumerate(zip(range(len(IT)),IT)):
        c=RoundedRectangle(width=.34,height=.34,corner_radius=.05,color=GRIS,stroke_width=2.2); g.add(VGroup(c,(lambda z:z.shift(UP*(c.get_bottom()[1]+.09-z[0][0].get_bottom()[1])))(tx(t,fs=27).next_to(c,RIGHT,buff=.15))))
    g.arrange(RIGHT,buff=.52); n=mt(nombre+":",c=AZ,fs=36); n.next_to(g,LEFT,buff=.42)
    o=VGroup(n,g); o.move_to([0,-3.5,0]); o.m=[None]*len(IT)
    for i,e in enumerate(est):
        if e!='-': o.m[i]=marca(o,i,e=='s'); o.add(o.m[i])
    return o
def marca(o,i,si=True):
    c=o[1][i][0].get_center(); m=VMobject(color=CQ if si else CM,stroke_width=6)
    if si: m.set_points_as_corners([c+[-.11,.02,0],c+[-.03,-.09,0],c+[.17,.19,0]])
    else:
        m.set_points_as_corners([c+[-.12,-.12,0],c+[.12,.12,0]]); m.add(Line(c+[-.12,.12,0],c+[.12,-.12,0],color=CM,stroke_width=6))
    return m.set_z_index(4)
from guion import G
TIPO={g[0]:g[1] for g in G}
def tipo(seg,i): return 'E' if (seg,i) in GLOSAS else TIPO[seg]
class Pieza(Scene):
    A="s01";Z=None;N=1
    def setup(s):
        s.cab=cabecera(); s.va=variable(s.N); s.nn=s.N; s.mk=tipo(s.A,0); s.mo=modo(s.mk); s.add(s.cab,s.va,s.mo)
        s.off=0 if s.A=="s01" else round(ini(s.A)*FPS)/FPS
        s.final=FIN if s.Z is None else round(ini(s.Z)*FPS)/FPS
    def play(s,*an,**k):
        # el rótulo LECTURA/GLOSA cambia solo, con la primera animación de cada pasaje
        if hasattr(s,'mk') and an and not isinstance(an[0],Wait) and not getattr(s,'fin_',False):
            t=s.ya()+.75; u=[x for x in TL if x['t0']<=t]
            if u and (m:=tipo(u[-1]['seg'],u[-1]['i']))!=s.mk:
                v=modo(m); an=list(an)+[FadeOut(s.mo),FadeIn(v)]; s.mo=v; s.mk=m
        super().play(*an,**k)
    def cap(s,n,*an,rt=.5):
        """Pasa a la escena n: cambia solo lo que cambia."""
        v=variable(n); an=list(an)+[FadeOut(s.va[0]),FadeIn(v[0],shift=UP*.09)]
        if CAPS[n-1][1]!=CAPS[s.nn-1][1]: an+=[FadeOut(s.va[1]),FadeIn(v[1])]
        else: v.submobjects[1]=s.va[1]
        s.play(*an,run_time=rt); s.va=v; s.nn=n
    def ya(s): return s.renderer.time+s.off
    def hasta(s,t):
        d=round((t-s.ya())*FPS)/FPS
        if d>=1/FPS: s.wait(d)
        elif d<-.25: print(f"ATRASO {type(s).__name__} {-d:.2f}s en t={t:.1f}")
    def en(s,g,i,dt=0):
        "Espera al segundo dt de la frase. Si tiempos.json trae 'mapa' (voz nueva), dt se traslada a la misma palabra."
        m=TM[(g,i)].get('mapa'); s.hasta(TM[(g,i)]['t0']+(float(np.interp(dt,*zip(*m))) if m and dt>0 else dt))
    def pal(s,g,i,w,dt=-.1):
        "Espera a que se diga la palabra w en la frase"
        x=TM[(g,i)]; s.hasta(x['t0']+next(t for v,t in x['palabras'] if v.strip('.,:;¿?¡!')==w)+dt)
    def leer(s,p,k,*an,rt=.5): s.play(p[k].animate.set_opacity(1),*an,run_time=rt)
    def tear_down(s): s.hasta(s.final); super().tear_down()
