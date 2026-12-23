import os,sys; sys.path.insert(0,os.environ.get("KIT_SCRIPTS","../../herramientas"))
from visual_ma import *
X=2**.5; Q=1+X; U=5.9
def racionales(B,w,c=X):
    'Todos los a/b irreducibles con b<=B a distancia menor que w de c. Devuelve (a/b-c, b)'
    b=np.arange(1,int(B)+1); M=int(np.ceil(B*w))+1; a=np.floor(b*c)[:,None]+np.arange(-M,M+2)[None,:]; bb=np.broadcast_to(b[:,None],a.shape); e=a/bb-c
    if c==X:                                   # sin cancelación cerca de la raíz de 2
        k=a+X*bb>0; e=np.where(k,(a*a-2.0*bb*bb)/(bb*np.where(k,a+X*bb,1)),e)
    k=(np.abs(e)<w)&(np.gcd(np.abs(a).astype(np.int64),bb)==1); return e[k],bb[k]
def delta(N,c=X): return float(np.abs(racionales(N,min(1,1.2/N) if N>1 else 1,c)[0]).min())
def delta_s(N): return float(np.mean([delta(int(N*q)) for q in np.linspace(1,1.3,14)]))   # nunca mayor que delta(N)
GL={c:nota(c,30,PAPEL) for c in "0123456789/"}
def fraccion(N):
    g=VGroup(*[GL[c].copy().move_to([.235*i,0,0]) for i,c in enumerate(f"1/{N}")]); return VGroup(Rectangle(width=g.width+.14,height=.4,stroke_width=0,fill_color=FONDO,fill_opacity=.9).move_to(g),g)
def rama(xs,hs,y0,col,sw,op=1):
    o=VMobject(stroke_color=col,stroke_width=sw,stroke_opacity=op)
    if len(xs): a=np.zeros((len(xs),4,3)); a[:,:,0]=xs[:,None]; a[:,:,1]=y0+hs[:,None]*np.array([0,1/3,2/3,1])[None,:]; o.points=a.reshape(-1,3)
    return o
class Grafico:
    'La función de Thomae como marcas de altura 1/b. kh y kv son las ampliaciones; F, si se marcan las que alcanzan la barra 1/N'
    def __init__(s,H,Y0,c=X,B0=80,tope=4.2): s.H=H;s.Y0=Y0;s.c=c;s.B0=B0;s.tope=tope;s.kh=1;s.kv=1;s.N=0;s.F=False;s.op=1
    def x(s,v): return (v-s.c)*U*s.kh
    def e(s,e): return e*U*s.kh
    def y(s,h): return s.Y0+min(h*s.H*s.kv,s.tope)
    def p(s,v,h=0,dy=0): return np.array([s.x(v),s.y(h)+dy,0])
    def marcas(s):
        e,b=racionales(s.B0*s.kv,7.15/(U*s.kh),s.c); al=(b<=s.N)&(np.abs(e)<1) if s.F else b<0; f=lambda k,c,w,o=1:rama(s.e(e[k]),np.minimum(s.H*s.kv/b[k],s.tope),s.Y0,c,w,o)
        return VGroup(f(~al,AZ,1.7,s.op),f(al,CM,3.4),*[Dot([s.e(z),s.y(1/q),0],radius=.055,color=CM) for z,q in zip(e[al],b[al]) if s.H*s.kv/q<s.tope-.1])
    def solo(s,b,col,sw=4):
        e,q=racionales(b,7.15/(U*s.kh),s.c); k=q==b; return VGroup(rama(s.e(e[k]),np.full(k.sum(),s.H*s.kv/b),s.Y0,col,sw),*[Dot([s.e(z),s.y(1/b),0],radius=.06,color=col) for z in e[k]])
    def eje(s): return Line([-7.2,s.Y0,0],[7.2,s.Y0,0],color=EJE,stroke_width=2)
    def nums(s,L=(1,2),dy=-.38): return VGroup(*[mt(str(k),fs=32,c=GRIS).move_to(s.p(k,0,dy)) for k in L if abs(s.x(k))<6.9])
def linea(y,col,lab=None,x=6.3,dash=False,dy=.27):
    g=VGroup((DashedLine if dash else Line)([-7.2,y,0],[7.2,y,0],color=col,stroke_width=3.5))
    if lab is not None: z=fraccion(lab) if isinstance(lab,int) else VGroup(BackgroundRectangle(m:=mt(lab,c=col,fs=38),color=FONDO,fill_opacity=.9,buff=.06),m); g.add(z.move_to([x,y+dy,0]))
    return g.set_z_index(6)
def ventana(x0,d,y0,y1): return VGroup(Rectangle(width=max(2*d,.001),height=y1-y0,stroke_width=0,fill_color=MENTA,fill_opacity=.30).move_to([x0,(y1+y0)/2,0]),*[DashedLine([x0+z*d,y0-.05,0],[x0+z*d,y1,0],color=MENTA,stroke_width=3.5,dash_length=.09) for z in (-1,1)]).set_z_index(5)
def lista_(e="--"): return lista("T",e)
class Escena(Pieza):
    def W(s,g,i,w,d=-.1): s.pal(g,i,w,d)
    def resto(s,*no): return [m for m in s.mobjects if m not in (s.cab,s.va,s.mo,*no)]
    def fin(s,*no,rt=.5): s.hasta(s.final-rt-.04); s.play(*[FadeOut(m) for m in s.resto(*no)],run_time=rt)

class E1(Escena):
    A="s01";Z="s03";N=1
    def construct(s):
        H,Y0=2.75,-2.25; f=ValueTracker(0); e,b=racionales(80,7.15/U); h0=np.where(b<=32,((1/b)**.75-(1/32)**.75)/(1-(1/32)**.75),0)*1.25; c0=ValueTracker(0)
        def reg():
            t=f.get_value(); h=(1-t)*h0+t*H/b; k=h>.004; return VGroup(rama(e[k]*U,h[k],Y0,interpolate_color(ManimColor(EJE),ManimColor(AZ),t),2-.3*t))
        G=Grafico(H,Y0); K=always_redraw(reg); s.play(FadeIn(K),FadeIn(nx:=G.nums()),run_time=.8)
        s.W("s01",0,"altas",-.2); v=[(1,"1"),(1.5,r"\frac32"),(4/3,r"\frac43"),(1.25,r"\frac54")]; hh=lambda q:((1/q)**.75-(1/32)**.75)/(1-(1/32)**.75)*1.25
        L=VGroup(*[mt(l,fs=30).next_to([G.x(x),Y0+hh(q),0],UP,buff=.1) for (x,l),q in zip(v,(1,2,3,4))]); s.play(LaggedStart(*[FadeIn(z) for z in L],lag_ratio=.3),run_time=1.4)
        s.W("s01",1,"altura",-.3); s.play(FadeOut(L),run_time=.3); s.play(f.animate.set_value(1),run_time=1.9)
        al=VGroup()
        for x,q,l,sg in ((1.5,2,r"\tfrac12",1),(4/3,3,r"\tfrac13",-1)):
            X0=G.x(x)+.18*sg; a=DoubleArrow([X0,Y0,0],[X0,G.y(1/q),0],buff=0,color=ORO,stroke_width=3,tip_length=.13); al.add(VGroup(a,mt(l,c=ORO,fs=40).next_to(a,RIGHT if sg>0 else LEFT,buff=.1).add_background_rectangle(color=FONDO,opacity=.85,buff=.05)))
        s.W("s01",1,"denominador",-.6); s.play(FadeIn(al),run_time=.6)
        s.en("s02",0,-.6); s.cap(2,FadeOut(al)); K.clear_updaters()
        p=panel(r"\textbf{Definición 8.2.} La función de Thomae es la función $T\colon\mathbb R\to\mathbb R$ definida por",r"$T(x)=\frac1b$ si $x$ es el racional cuya forma irreducible es $\frac ab$,",r"y $T(x)=0$ si $x$ es irracional.")
        s.play(FadeIn(p),run_time=.3); s.leer(p,0); s.W("s02",0,"uno",-.2); s.leer(p,1); s.W("s02",0,"cero",-.5); s.leer(p,2)
        s.en("s02",1,-.1); s.play(K.animate.set_stroke(opacity=.3),run_time=.3); g=VGroup(); col=(PAPEL,ORO,MENTA)
        for q,w,l in ((1,"enteros","1"),(2,"mitades",r"\frac12"),(3,"tercios",r"\frac13")):
            s.W("s02",1,w,-.2); r=G.solo(q,col[q-1]); y=G.y(1/q); r.add(DashedLine([-7.0,y,0],[6.4,y,0],color=col[q-1],stroke_width=1.8,dash_length=.06),mt(l.replace("frac","tfrac"),c=col[q-1],fs=36).move_to([6.72,y+{1:0,2:.16,3:-.14}[q],0])); g.add(r); s.play(FadeIn(r),run_time=.6)
        s.en("s02",2,-.1); s.play(FadeOut(g),K.animate.set_stroke(opacity=1),run_time=.5); s.W("s02",2,"eje",-.6); z=Line([-7.2,Y0,0],[7.2,Y0,0],color=ORO,stroke_width=5).set_z_index(7); s.play(Create(z),run_time=1.1)
        s.fin()

class E2(Escena):
    A="s03";Z="s05";N=3
    def construct(s):
        G=Grafico(2.7,-2.4); K=G.marcas(); C=lista_(); p=panel(r"\textbf{Teorema 8.19} (la función de Thomae)\textbf{.}",r"La función de Thomae es discontinua en cada racional",r"y continua en cada irracional.")
        s.play(FadeIn(p),FadeIn(K),FadeIn(G.nums()),run_time=.4); s.leer(p,0); s.W("s03",0,"La",-.1); s.leer(p,1); s.play(FadeIn(C[0],C[1][0]),run_time=.4)
        s.W("s03",0,"continua",-.3); s.leer(p,2); s.play(FadeIn(C[1][1]),run_time=.4)
        s.W("s03",1,"irracionales",-.1); er,_=racionales(9,1.06); er=np.sort(er)[::2]; xs=np.sort(np.concatenate([er,er+2**.5/41]))*U; qr=set(np.round(er*U,6)); D=VGroup(*[Dot([x,G.Y0,0],radius=.07,color=(CM if round(x,6) in qr else ORO)) for x in xs]).set_z_index(8)
        ra=tx("racionales",fs=32,c=CM).move_to([-2.0,.95,0]); ir=tx("irracionales",fs=32,c=ORO).move_to([2.0,.95,0]); s.play(LaggedStart(*[FadeIn(d,scale=1.8) for d in D],lag_ratio=.05),FadeIn(ra),FadeIn(ir),run_time=2.2)
        # qué pide la continuidad
        s.en("s04",0,-.6); s.cap(4,*[FadeOut(m) for m in s.resto()]); fn=lambda x:-.75+.42*x+.35*np.sin(1.25*x); cu=FunctionGraph(fn,x_range=[-6.2,6.2],color=AZ,stroke_width=5); s.play(Create(cu),run_time=1.2)
        x0=.6; y0=fn(x0); P=Dot([x0,y0,0],radius=.12,color=ORO).set_z_index(8); s.W("s04",0,"punto",-.2); s.play(FadeIn(P,scale=2),run_time=.5)
        ep=ValueTracker(1.05); de=ValueTracker(.01); ban=always_redraw(lambda:VGroup(*[Line([-6.4,y0+z*ep.get_value(),0],[6.4,y0+z*ep.get_value(),0],color=PAPEL,stroke_width=3) for z in (-1,1)],Rectangle(width=12.8,height=2*ep.get_value(),stroke_width=0,fill_color=PAPEL,fill_opacity=.07).move_to([0,y0,0])))
        le=always_redraw(lambda:mt(r"\varepsilon",fs=42).move_to([6.05,y0+ep.get_value()/2,0])); s.W("s04",0,"altura",-.3); s.play(FadeIn(ban),FadeIn(le),run_time=.6)
        ve=always_redraw(lambda:VGroup(Rectangle(width=2*de.get_value(),height=2*ep.get_value(),stroke_width=0,fill_color=MENTA,fill_opacity=.25).move_to([x0,y0,0]),*[DashedLine([x0+z*de.get_value(),-2.75,0],[x0+z*de.get_value(),y0+ep.get_value(),0],color=MENTA,stroke_width=3.5,dash_length=.09) for z in (-1,1)])); ld=always_redraw(lambda:mt(r"\delta",c=MENTA,fs=42).move_to([x0+de.get_value()/2,-2.9,0]))
        def cabe(q):
            t=np.linspace(0,4,4001); k=np.maximum(np.abs(fn(x0+t)-y0),np.abs(fn(x0-t)-y0))<q; return t[np.argmin(k)-1]*.92
        s.W("s04",1,"ventana",-.3); s.add(ve); s.play(FadeIn(ld),de.animate.set_value(cabe(1.05)),run_time=1.3)
        s.W("s04",1,"menos",-.2); s.play(ep.animate.set_value(.45),de.animate.set_value(cabe(.45)),run_time=1.3); s.fin()

class E3(Escena):
    A="s05";Z="s07";N=5
    def construct(s):
        C=lista_(); s.add(C); G=Grafico(2.7,-2.4,c=1.5); z=ValueTracker(0)
        def mar(): G.kh=np.exp(z.get_value()); return G.marcas()
        K=always_redraw(mar); s.play(FadeIn(K),FadeIn(nx:=G.nums()),run_time=.4)
        p=panel(r"\textit{Demostración.} Sea $p$ un racional de forma irreducible $\frac ab$, de modo que $T(p)=\frac1b>0$, y sea $\varepsilon=\frac1b$.",r"Todo intervalo $(p-\delta,p+\delta)$ contiene un irracional $x$,",r"y $|T(x)-T(p)|=\frac1b$, que no es menor que $\varepsilon$.",r"Así, $T$ no es continua en $p$.")
        s.play(FadeIn(p),run_time=.3); s.leer(p,0); m=VGroup(Line(G.p(1.5),G.p(1.5,.5),color=CM,stroke_width=6),Dot(G.p(1.5,.5),radius=.11,color=CM),mt("p",c=CM,fs=40).move_to(G.p(1.5,0,-.42))).set_z_index(7); s.W("s05",0,"racional",-.2); s.play(FadeIn(m),run_time=.6)
        fl=DoubleArrow(G.p(1.5)+[-.32,0,0],G.p(1.5,.5)+[-.32,0,0],buff=0,color=PAPEL,stroke_width=4,tip_length=.16).set_z_index(7); lf=mt(r"\varepsilon=\tfrac1b",fs=40).next_to(fl,LEFT,buff=.15).add_background_rectangle(color=FONDO,opacity=.9,buff=.07).set_z_index(7); s.W("s05",0,"épsilon",-.2); s.play(FadeIn(fl),FadeIn(lf),run_time=.6)
        d=ValueTracker(1.9); ve=always_redraw(lambda:ventana(0,d.get_value(),G.Y0,G.Y0+1.75)); s.en("s05",1,-.05); s.leer(p,1,FadeIn(ve)); x=Dot([1.05,G.Y0,0],radius=.12,color=ORO).set_z_index(8); lx=mt("x",c=ORO,fs=40).move_to([1.05,G.Y0-.42,0]); s.W("s05",1,"irracional",-.2); s.play(FadeIn(x,scale=2),FadeIn(lx),run_time=.5)
        s.en("s05",2,-.05); s.leer(p,2); di=DoubleArrow([1.05,G.Y0,0],[1.05,G.y(.5),0],buff=0,color=ORO,stroke_width=4,tip_length=.16).set_z_index(7); gu=DashedLine(G.p(1.5,.5),[1.25,G.y(.5),0],color=ORO,stroke_width=2.5); s.W("s05",2,"diferencia",0); s.play(FadeIn(di),FadeIn(gu),run_time=.6)
        s.W("s05",2,"Así",-.1); s.leer(p,3)
        # tres medios
        s.en("s06",0,-.3); s.play(FadeOut(p,di,gu,lf,x,lx,nx),fl.animate.set_opacity(0),ReplacementTransform(m[2],q:=mt(r"\frac32",c=CM,fs=40).move_to(G.p(1.5,0,-.55))),run_time=.6); m.remove(m[2])
        irr=lambda:VGroup(*[Dot([v,G.Y0,0],radius=.075,color=ORO) for v in d.get_value()*np.array([-.78,-.41,.33,.71])]).set_z_index(8); I=always_redraw(irr)
        s.W("s06",0,"cerremos",-.2); s.add(I); s.play(d.animate.set_value(.75),run_time=1.0); s.play(z.animate.set_value(1.25),d.animate.set_value(1.9),run_time=1.1); s.W("s06",0,"cero",-.9); s.play(d.animate.set_value(.75),run_time=.9)
        s.play(z.animate.set_value(2.6),d.animate.set_value(1.9),run_time=1.2)
        s.W("s06",1,"toda",-.3); fl2=DoubleArrow(G.p(1.5)+[-.32,0,0],G.p(1.5,.5)+[-.32,0,0],buff=0,color=PAPEL,stroke_width=4,tip_length=.16).set_z_index(7); lf=mt(r"\tfrac12",fs=44).next_to(fl2,LEFT,buff=.12).add_background_rectangle(color=FONDO,opacity=.9,buff=.06).set_z_index(7); s.play(FadeIn(fl2),FadeIn(lf),run_time=.5)
        s.W("s06",1,"salto",-.1); s.play(z.animate.set_value(3.6),d.animate.set_value(.8),run_time=1.0); s.play(Create(marca(C,0)),run_time=.6); s.fin()

class E4(Escena):
    A="s07";Z="s14";N=6
    def construct(s):
        C=lista_("s-"); s.add(C); G=Grafico(2.75,-2.35); K=G.marcas(); Y0=G.Y0; s.add_ = None
        p=panel(r"Sea ahora $x$ irracional, de modo que $T(x)=0$, y sea $\varepsilon>0$.",r"Por la propiedad arquimediana, hay un natural $N\ge1$ con $\frac1N<\varepsilon$.",r"La idea es que, cerca de $x$, solo hay una cantidad finita de racionales con denominador pequeño,",r"y podemos alejarnos de todos ellos.")
        s.play(FadeIn(p),FadeIn(K),FadeIn(G.eje()),run_time=.4); s.leer(p,0); x=Dot([0,Y0,0],radius=.12,color=ORO).set_z_index(8); lx=mt("x",c=ORO,fs=42).move_to([0,Y0-.42,0]); s.W("s07",0,"equis",-.1); s.play(FadeIn(x,scale=2),FadeIn(lx),run_time=.5)
        eps=linea(G.y(.41),GRIS,r"\varepsilon",x=6.55,dash=True); s.W("s07",0,"épsilon",-.2); s.play(FadeIn(eps),run_time=.5)
        s.en("s07",1,-.05); s.leer(p,1); ba=VGroup(linea(G.y(1/3),PAPEL)[0],(lambda t:VGroup(BackgroundRectangle(t,color=FONDO,fill_opacity=.9,buff=.05),t))(mt(r"\tfrac1N",fs=40)).move_to([6.05,G.y(1/3)-.33,0])).set_z_index(6); s.W("s07",1,"ene",-.2); s.play(FadeIn(ba),run_time=.6)
        s.en("s07",2,-.05); s.leer(p,2); G.N=3;G.F=True; K2=G.marcas(); s.W("s07",2,"finita",-.2); s.play(FadeIn(K2[1:]),run_time=.6); s.W("s07",2,"alejarnos",-.4); s.leer(p,3); s.play(FadeOut(K2[1:]),run_time=.5)
        # el ejemplo
        s.en("s08",0,-.3); lx2=mt(r"x=\sqrt2",c=ORO,fs=42).move_to([0,Y0-.45,0]); s.play(FadeOut(p),FadeOut(eps),ReplacementTransform(lx,lx2),run_time=.5); b3=linea(G.y(1/3),PAPEL,3,dy=-.27); s.W("s08",0,"barra",-.1); s.play(FadeOut(ba),FadeIn(b3),run_time=.5)
        s.W("s08",0,"marcas",-.1); qu=mt("?",c=CM,fs=80).move_to([0,1.1,0]); s.play(FadeIn(qu,scale=1.4),run_time=.5)
        # el conjunto F
        s.en("s09",0,-.3); p=panel(r"Sea $F$ el conjunto de los racionales de $(x-1,x+1)$ cuya forma irreducible $\frac ab$ tiene denominador $b\le N$.",r"Este conjunto es finito.",r"En efecto, para cada $b$ entre $1$ y $N$, la condición $\bigl|\frac ab-x\bigr|<1$ equivale a $bx-b<a<bx+b$,",r"y un intervalo abierto de longitud $2b$ contiene a lo sumo $2b+1$ enteros.")
        s.play(FadeOut(qu),FadeIn(p),run_time=.4); s.leer(p,0); bo=VGroup(*[DashedLine([z*U,Y0-.15,0],[z*U,Y0+2.95,0],color=GRIS,stroke_width=2,dash_length=.07) for z in (-1,1)],mt("x-1",c=GRIS,fs=34).move_to([-U,Y0-.42,0]),mt("x+1",c=GRIS,fs=34).move_to([U,Y0-.42,0]))
        s.W("s09",0,"distancia",-.1); s.play(FadeIn(bo),run_time=.5); s.W("s09",0,"denominador",-.1); s.play(FadeIn(K2[1:]),run_time=.7); s.W("s09",0,"Este",-.1); s.leer(p,1)
        s.en("s09",1,-.05); s.leer(p,2); s.W("s09",1,"contiene",-.2) ; s.leer(p,3)
        # por filas
        s.en("s10",0,-.3); s.play(FadeOut(p),run_time=.4); filas=VGroup()
        for q,w,n,y in ((1,"Enteros",2,1.75),(2,"Mitades",2,1.3),(3,"Tercios",4,.85)):
            e,b=racionales(q,1); e=e[b==q]; assert len(e)==n; s.W("s10",0,w,-.2)
            f=VGroup(Line([-U,y,0],[U,y,0],color=TRAZO,stroke_width=2),*[Dot([v*U,y,0],radius=.09,color=CM) for v in e],mt(f"b={q}",fs=32,c=GRIS).move_to([-6.45,y,0]),mt(str(n),fs=40,c=CM).move_to([6.4,y,0])); filas.add(f); s.play(FadeIn(f[0],f[-2]),LaggedStart(*[FadeIn(d,scale=2) for d in f[1:-2]],lag_ratio=.25),run_time=.7); s.play(FadeIn(f[-1]),run_time=.25)
        s.W("s10",1,"ocho",-.3); s.play(*[Indicate(f[-1],color=CM,scale_factor=1.5) for f in filas],run_time=.9); s.W("s10",1,"ninguna",-.1); s.play(Indicate(x,color=ORO,scale_factor=2),run_time=.9)
        # delta
        s.en("s11",0,-.3); p=panel(r"Ninguno de ellos es $x$, que es irracional. Sea $\delta$ el menor de los números $1$ y $|r-x|$ con $r\in F$,",r"que es positivo por ser el mínimo de una cantidad finita de positivos.")
        s.play(FadeOut(filas),FadeIn(p),run_time=.4); s.leer(p,0); e,b=racionales(3,1); e=e[np.argsort(-np.abs(e))]; yy=lambda i:.75-.115*i
        seg=VGroup(*[Line([0,yy(i),0],[v*U,yy(i),0],color=CM,stroke_width=4) for i,v in enumerate(e)]); s.W("s11",0,"distancias",-.4); s.play(LaggedStart(*[Create(q) for q in seg],lag_ratio=.15),run_time=1.7)
        dd=delta(3); ya=G.y(1/3)+.2; de=VGroup(DoubleArrow([-dd*U,ya,0],[0,ya,0],buff=0,color=MENTA,stroke_width=4,tip_length=.13),mt(r"\delta",c=MENTA,fs=40).move_to([-dd*U/2,ya+.3,0])).set_z_index(8)
        s.en("s11",1,-.05); s.leer(p,1); s.play(*[q.animate.set_stroke(opacity=.25) for q in seg[:-1]],seg[-1].animate.set_color(MENTA).set_stroke(width=8),run_time=.6); s.W("s11",1,"finita",-.2); s.play(ReplacementTransform(seg[-1],de[0]),FadeIn(de[1]),FadeOut(seg[:-1]),run_time=.8)
        # ventana
        s.en("s12",0,-.3); s.play(FadeOut(p),run_time=.3); t=ValueTracker(1e-3); V=always_redraw(lambda:ventana(0,t.get_value()*U,Y0,G.y(1/3))); c43=mt(r"\tfrac43",c=CM,fs=42).move_to([-dd*U-.26,G.y(1/3)+.36,0]).set_z_index(8); s.W("s12",0,"cercana",-.2); s.play(FadeIn(c43),run_time=.4); s.add(V); s.play(t.animate.set_value(dd),run_time=1.3)
        s.W("s12",0,"ninguna",-.2); fo=Rectangle(width=2*dd*U,height=G.y(1/3)-Y0,stroke_color=MENTA,stroke_width=6).move_to([0,(G.y(1/3)+Y0)/2,0]).set_z_index(7); s.play(Create(fo),run_time=.9); s.play(FadeOut(fo),run_time=.4)
        # y en la ventana
        s.en("s13",0,-.3); p=panel(r"Sea $y$ con $|y-x|<\delta$.",r"Si $y$ es irracional, $|T(y)-T(x)|=0<\varepsilon$.",r"Si $y$ es racional, no está en $F$, y el denominador $b$ de su forma irreducible es mayor que $N$,",r"y $|T(y)-T(x)|=\frac1b<\frac1N<\varepsilon$.",r"Así, $T$ es continua en $x$. $\blacksquare$")
        z=ValueTracker(0)
        def mar(): G.kh=np.exp(z.get_value()); return G.marcas()
        KZ=always_redraw(mar); VZ=always_redraw(lambda:ventana(0,dd*U*np.exp(z.get_value()),Y0,G.y(1/3))); s.remove(K,K2,*K2,V); s.add(KZ,VZ)
        s.play(FadeIn(p),FadeOut(c43,de,bo),run_time=.4); s.leer(p,0,z.animate.set_value(np.log(4.2)),rt=1.0)
        px=lambda e:e*U*4.2; yv=ValueTracker(.036); Yp=always_redraw(lambda:Dot([px(yv.get_value()),Y0,0],radius=.10,color=PAPEL).set_z_index(9)); ly=always_redraw(lambda:mt("y",fs=40).move_to([px(yv.get_value()),Y0-.42,0]).set_z_index(9)); s.play(FadeIn(Yp),FadeIn(ly),run_time=.4)
        s.W("s13",0,"irracional",-.3); s.leer(p,1); s.play(yv.animate.set_value(.058),run_time=.8)
        s.en("s13",1,-.05); s.leer(p,2); r=11/8-X; s.play(yv.animate.set_value(r),run_time=.8); ma=VGroup(Line([px(r),Y0,0],[px(r),G.y(1/8),0],color=PAPEL,stroke_width=6),Dot([px(r),G.y(1/8),0],radius=.07,color=PAPEL),mt(r"\tfrac1b",fs=38).next_to([px(r),G.y(1/8),0],RIGHT,buff=.12).add_background_rectangle(color=FONDO,opacity=.7,buff=.04)).set_z_index(9); s.play(Create(ma[0]),FadeIn(ma[1:]),run_time=.6)
        s.W("s13",1,"función",-.1); s.leer(p,3); e2=linea(G.y(.41),GRIS,r"\varepsilon",x=6.0,dash=True); s.play(FadeIn(e2),run_time=.5)
        s.en("s13",2,-.05); s.leer(p,4); s.play(Create(marca(C,1)),run_time=.7); s.fin()

class E5(Escena):
    A="s14";Z="s15";N=7
    def construct(s):
        C=lista_("ss"); s.add(C); G=Grafico(3.3,-2.35); G.F=True; Y0=G.Y0; t=ValueTracker(0); n=ValueTracker(3); d=ValueTracker(delta(3)); c=ValueTracker(X); lib=ValueTracker(1)
        def mar(): G.kh=Q**(2*t.get_value()); G.kv=Q**t.get_value(); G.N=int(n.get_value()+1e-6); G.c=X if c.get_value()==X else c.get_value(); return G.marcas()
        K=always_redraw(mar); yb=lambda:Y0+G.H*Q**t.get_value()/n.get_value(); px=lambda e:e*U*Q**(2*t.get_value())
        tp=np.zeros((60,8,4),np.uint8); tp[:,:,:3]=[int(FONDO[i:i+2],16) for i in (1,3,5)]; tp[:,:,3]=np.clip(np.linspace(1.6,0,60),0,1)[:,None]*255
        tp=ImageMobject(tp); tp.stretch_to_fit_width(14.4).stretch_to_fit_height(.75).move_to([0,1.5,0]).set_z_index(3)
        BA=always_redraw(lambda:VGroup(Line([-7.2,yb(),0],[7.2,yb(),0],color=PAPEL,stroke_width=3.5),fraccion(int(n.get_value()+1e-6)).move_to([6.3,yb()+.27,0])).set_z_index(6)); V=always_redraw(lambda:ventana(0,px(d.get_value()),Y0,yb()))
        x=Dot([0,Y0,0],radius=.12,color=ORO).set_z_index(8); lx=mt(r"x=\sqrt2",c=ORO,fs=42).move_to([0,Y0-.45,0]); s.add(tp)
        def cu(N): return tx(rf"entre $x-1$ y $x+1$, alcanzan la barra {len(racionales(N,1)[0])} marcas",fs=32,c=CM).align_to([-6.4,0,0],LEFT).align_to([0,2.0,0],UP).set_z_index(7)
        s.T=cu(3); s.play(*[FadeIn(m) for m in (K,BA,V,x,lx,s.T)],run_time=.4)
        def baja(N,l,b,v,lado,viejo,rt=1.0):
            s.play(n.animate.set_value(N),*([FadeOut(viejo)] if viejo else []),run_time=rt); n.set_value(N); z=mt(l,c=CM,fs=36).move_to([px(v-X)+lado*.13,Y0+G.H*Q**t.get_value()/b+.42,0]).set_z_index(8); T2_=cu(N)
            s.play(FadeIn(z),FadeOut(s.T),FadeIn(T2_),run_time=.3); s.T=T2_; s.play(d.animate.set_value(delta(N)),run_time=.9); return z
        s.W("s14",0,"bajemos"); z=baja(5,r"\frac75",5,7/5,-1,None,1.7)
        s.W("s14",1,"Acerquémonos",.05); s.play(t.animate.set_value(1),FadeOut(z),run_time=1.4); z=baja(12,r"\frac{17}{12}",12,17/12,1,None)
        s.hasta(TM[("s14",1)]['t1']-.1); s.play(t.animate.set_value(2),FadeOut(z),run_time=1.4); z=baja(29,r"\frac{41}{29}",29,41/29,-1,None)
        s.en("s14",2,0); s.play(FadeOut(z,s.T),run_time=.4); fr=tx(r"para cada altura $\varepsilon$ hay una ventana $\delta$",fs=36,c=MENTA).align_to([-6.4,0,0],LEFT).align_to([0,2.0,0],UP).set_z_index(7)
        n.add_updater(lambda m:m.set_value(29*Q**(t.get_value()-2))); d.add_updater(lambda m:m.set_value(min(m.get_value(),delta_s(n.get_value())))); s.add(n,d)
        R=TM[("s14",2)]['t1']-s.ya()+1.2; s.play(t.animate(rate_func=lambda a:smooth(a,4)).set_value(5.65),FadeIn(fr,rate_func=squish_rate_func(smooth,.33,.43)),run_time=R); n.clear_updaters(); d.clear_updaters(); s.remove(n,d)
        # cualquier irracional
        s.en("s14",3,-.9); todo=(K,BA,V,lx); s.play(*[FadeOut(m) for m in todo],FadeOut(x),run_time=.5); t.set_value(0); n.set_value(5); d.set_value(delta(5)); s.play(*[FadeIn(m) for m in (K,BA,V,x,lx)],run_time=.5)
        for v,l,w in ((3**.5,r"x=\sqrt3","ejemplo"),((1+5**.5)/2,r"x=\tfrac{1+\sqrt5}2","marca"),(np.e-1,r"x=e-1","todos")):
            s.W("s14",3,w,-.6); l2=mt(l,c=ORO,fs=42).move_to([0,Y0-.45,0]); s.play(d.animate.set_value(1e-4),FadeOut(lx),run_time=.3); s.play(c.animate.set_value(v),run_time=.8); s.play(d.animate.set_value(delta(5,v)),FadeIn(l2),run_time=.5); lx=l2
        s.fin()

class E6(Escena):
    A="s15";N=8
    def construct(s):
        G=Grafico(2.3,-2.2); K=G.marcas(); s.play(FadeIn(K),FadeIn(G.nums()),run_time=.4)
        f=lambda a,b,y,c:VGroup(tx(a,fs=38,c=c),tx(b,fs=38)).arrange(RIGHT,buff=.3).move_to([0,y,0]); a=f("continua",r"justo en los racionales",1.45,MENTA); b=f("discontinua",r"en los irracionales",.85,CM);
        for z in (a,b): z[1].align_to([-1.0,0,0],LEFT); z[0].align_to([-1.3,0,0],RIGHT)
        s.W("s15",0,"continua",-.2); s.play(FadeIn(a),run_time=.6); s.W("s15",0,"discontinua",-.2); s.play(FadeIn(b),run_time=.6)
        s.W("s15",1,"existe",-.4); X1=VGroup(Line([-3.7,.55,0],[3.5,1.75,0]),Line([-3.7,1.75,0],[3.5,.55,0])).set_color(CM).set_stroke(width=6).set_z_index(9); s.play(Create(X1),run_time=.8); s.W("s15",1,"teorema",-.1); s.play(VGroup(a,b,X1).animate.set_opacity(.3),run_time=.4)
        te=VGroup(nota("TEOREMA 8.21  ·  BAIRE, 1899",24,ORO)).move_to([0,.1,0]).add_background_rectangle(color=FONDO,opacity=.9,buff=.12); s.play(FadeIn(te),run_time=.6)
        s.hasta(TM[("s15",2)]['t1']+1.4); s.fin_=True
        t=Text("Análisis in extenso",font="Lora",font_size=46,color=PAPEL,weight=MEDIUM); L=emblema(1.15)
        c=Group(L,t,nota("VOLUMEN I   ·   A. PEÑA",22,ORO),nota("Narración con la voz sintética de Matemática Abierta. Animación en Manim.",18),nota("Música de apertura: «Simple Piano Logo», de _MC5_ (CC BY 4.0), adaptada.",18)).arrange(DOWN,buff=.36)
        s.play(*[FadeOut(k) for k in s.mobjects],run_time=.6); s.play(FadeIn(c),run_time=.8); s.hasta(s.final-.7); s.play(FadeOut(c),run_time=.62)
