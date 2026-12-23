import os,sys; sys.path.insert(0,os.environ.get("KIT_SCRIPTS","../../herramientas"))
from visual_ma import *
T2=TexTemplate(tex_compiler="xelatex",output_format=".xdv",preamble=T.preamble.replace(r"\begin{minipage}{14.9cm}",r"\begin{minipage}{7.5cm}"))
R2=2**.5; u=1.7; O=np.array([-5.75,-1.5,0]); XD=.15      # escala del dibujo, origen, borde del texto a la derecha
def P(x,y=0): return O+u*np.array([x,y,0])
def rec(x,y,w,h,col=AZ,op=.35,sw=2.5): return Rectangle(width=w*u,height=h*u,stroke_color=col,stroke_width=sw,fill_color=col,fill_opacity=op).move_to(P(x+w/2,y+h/2))
def pd(*fr,y=1.95):
    'Texto del libro en la columna derecha'
    t=Tex(*[f+" " for f in fr],color=TI,font_size=30,tex_template=T2,tex_environment="libro"); t.align_to([XD,0,0],LEFT).align_to([0,y,0],UP)
    for q in t: q.set_opacity(.15)
    return t
def marca_s(v,l,col=PAPEL,dx=0): return VGroup(Dot(P(v),radius=.11,color=col),mt(l,c=col,fs=38).move_to(P(v)+[dx,-1.3,0])).set_z_index(8)
def nudo(v,col=ORO,r=.1): return Dot(P(v),radius=r,color=col).set_z_index(8)
def suelo_():
    'La regla cuelga del suelo sobre el que se apoya el cuadrado'
    K=Regla(U=u,c=(0-O[0])/u,y=O[1],H=-.6,corte=R2).marcas();
    for o in K:
        a=o.points.reshape(-1,4,3); o.points=a[a[:,0,0]<-.95].reshape(-1,3)
    return VGroup(K,Line([-7.2,O[1],0],[-.95,O[1],0],color=EJE,stroke_width=2),*[mt(str(k),fs=30,c=GRIS).move_to(P(k)+[0,-.86,0]) for k in (0,1,2)])
def dibujo(k): return nota(f"dibujo: s = {k}",19,GRIS).move_to([5.3,-2.75,0])
def lista_(e="---"): return lista("A",e)
class Escena(Pieza):
    def W(s,g,i,w,d=-.1): s.pal(g,i,w,d)
    def resto(s,*no): return [m for m in s.mobjects if m not in (s.cab,s.va,s.mo,*no)]
    def fin(s,*no,rt=.5): s.hasta(s.final-rt-.04); s.play(*[FadeOut(m) for m in s.resto(*no)],run_time=rt)

class E1(Escena):
    A="s01";Z="s03";N=1
    def construct(s):
        c=ValueTracker(1.5); z=ValueTracker(np.log(3.6)); r=lambda:Regla(U=np.exp(z.get_value()),c=c.get_value(),y=-1.3,H=1.9)
        K=always_redraw(lambda:r().marcas()); s.play(FadeIn(K),run_time=.9)
        pts=[]
        def pto(v,l,col=ORO):
            g=always_redraw(lambda:VGroup(Dot(r().p(v),radius=.12,color=col),mt(l,c=col,fs=38).move_to(r().p(v,-.72 if 'frac' in l else -.5)))); g.set_z_index(8); return g
        a,b=pto(1,"1",PAPEL),pto(2,"2",PAPEL); s.W("s01",0,"racionales"); s.play(FadeIn(a),FadeIn(b),run_time=.5)
        def medio(x,y,l,rt=.8):
            R=r(); f=VGroup(*[DoubleArrow(R.p(p,2.15),R.p(q,2.15),buff=.03,color=ORO,stroke_width=3,tip_length=.16) for p,q in ((x,(x+y)/2),((x+y)/2,y))]); m=pto((x+y)/2,l)
            s.play(FadeIn(m),*[GrowFromCenter(k) for k in f],run_time=rt); return m,f
        s.W("s01",0,"medio",-.4); m,f=medio(1,2,r"\frac32")
        s.en("s01",1,.1); s.play(FadeOut(f),run_time=.3); s.W("s01",1,"otro",-.3); m2,f=medio(1,1.5,r"\frac54",.7)
        s.W("s01",1,"Por",0); s.play(FadeOut(f),run_time=.3); s.play(c.animate.set_value(1.375),z.animate.set_value(np.log(27)),run_time=1.7); m3,f=medio(1.25,1.5,r"\frac{11}8",.6)
        s.play(FadeOut(f),run_time=.25); s.play(c.animate.set_value(1.4142),z.animate.set_value(np.log(500)),run_time=2.2)
        s.hasta(TM[("s01",2)]['t1']+1.1); s.play(FadeOut(K,a,b,m,m2,m3),run_time=.4)
        # la diagonal
        x0=np.array([-1.6,-1.95,0]); U=1.85; Q=lambda x,y:x0+U*np.array([x,y,0]); s.cap(2)
        g=Regla(U=U,c=(0-x0[0])/U,y=x0[1],H=-.6); G=VGroup(g.marcas(),Line([-7.2,x0[1],0],[7.2,x0[1],0],color=EJE,stroke_width=2),*[mt(str(k),fs=32,c=GRIS).move_to(Q(k,0)+[0,-.88,0]) for k in (0,1,2)])
        s.en("s02",0,.1); s.play(FadeIn(G),run_time=.5); pol=lambda *v,col=AZ,op=.35:Polygon(*[Q(*p) for p in v],color=col,stroke_width=3,fill_color=col,fill_opacity=op)
        ch=pol((0,0),(1,0),(1,1),(0,1)); s.play(GrowFromPoint(ch,Q(0,0)),run_time=.7); un=mt("1",fs=36).next_to(ch,RIGHT,buff=.12); s.play(FadeIn(un),run_time=.3)
        s.W("s02",0,"otro",-.1); di=Line(Q(0,0),Q(1,1),color=ORO,stroke_width=5); s.play(Create(di),run_time=.6)
        gr=pol((0,0),(1,1),(0,2),(-1,1),col=ORO,op=.12); s.play(Create(gr),run_time=1)
        t=[pol((0,1),(0,0),(1,1)),pol((0,1),(1,1),(0,2)),pol((0,1),(0,2),(-1,1)),pol((0,1),(-1,1),(0,0))]; t0=[pol((0,0),(1,0),(1,1)),t[0].copy()]
        s.W("s02",1,"dos",-.1); s.play(*[FadeIn(q.set_fill(MENTA,.45).set_stroke(MENTA)) for q in t0],run_time=.5)
        s.W("s02",1,"grande",-.2); s.play(*[FadeOut(q) for q in t0],run_time=.3); s.play(LaggedStart(*[FadeIn(q.set_fill(ORO,.40).set_stroke(ORO)) for q in t],lag_ratio=.35),run_time=1.5)
        s.W("s02",1,"área",0); d2=VGroup(Circle(radius=.42,stroke_width=0,fill_color="#6b5f3f",fill_opacity=1),mt("2",c=PAPEL,fs=60)).move_to(Q(0,1)).set_z_index(9); s.play(FadeIn(d2),run_time=.4)
        s.W("s02",2,"regla",-.5); g2=VGroup(gr,*t); s.play(FadeOut(ch,un,di),run_time=.3); s.play(Rotate(g2,-PI/4,about_point=Q(0,0)),d2.animate.move_to(Q(R2/2,R2/2)),run_time=1.5)
        s.W("s02",2,"número",-.1); h=DashedLine(Q(R2,-.02),Q(R2,-.62),color=ORO,stroke_width=4); q=mt("?",c=ORO,fs=50).move_to(Q(R2,0)+[0,-1.42,0]); s.play(Create(h),FadeIn(q),run_time=.6)
        s.W("s02",3,"ningún",-.1); no=tx(r"$x^2\neq2$ para todo $x\in\mathbb Q$",fs=38).move_to([4.2,1.2,0]); nn=nota("TEOREMA 3.20",20,ORO).next_to(no,UP,buff=.22).align_to(no,LEFT); s.play(FadeIn(no,nn),run_time=.6)
        s.W("s02",3,"orden",-.2); s.play(Indicate(q,color=ORO,scale_factor=1.5),run_time=1); s.fin()

class E2(Escena):
    A="s03";Z="s05";N=3
    def construct(s):
        p=panel(r"\textbf{Definición 3.21.} Sea $A$ un subconjunto de un cuerpo ordenado $K$.",r"Un elemento $c\in K$ es una \textit{cota superior} de $A$ si $a\le c$ para todo $a\in A$.",r"Un elemento $s\in K$ es el \textit{supremo} de $A$ si es una cota superior de $A$",r"y es menor o igual que cualquier otra cota superior de $A$.",r"Es, por así decirlo, el lugar exacto donde el conjunto termina.")
        R=Regla(y=-2.2,H=1.15,corte=1,c=1); K=R.marcas(); nx=VGroup(*[mt(str(k),fs=32,c=GRIS).move_to(R.p(k,-.4)) for k in (0,1,2)]); la=mt(r"A=\{x\in\mathbb Q:x<1\}",c=AZ,fs=36).move_to([-4.3,-.72,0])
        s.play(FadeIn(p,K,nx),run_time=.4); s.leer(p,0); s.W("s03",0,"subconjunto"); s.play(FadeIn(la),run_time=.5)
        v=ValueTracker(2.45); par=always_redraw(lambda:Line(R.p(v.get_value(),0),R.p(v.get_value(),1.65),color=CM,stroke_width=6)); lc=always_redraw(lambda:mt("c",c=CM,fs=40).move_to(R.p(v.get_value(),1.88)))
        s.en("s03",1,-.05); s.leer(p,1); s.W("s03",1,"cota",-.3); s.play(FadeIn(par),FadeIn(lc),run_time=.4)
        s.play(v.animate.set_value(1.6),run_time=1); s.play(v.animate.set_value(2.2),run_time=.9)
        s.en("s03",2,-.05); s.leer(p,2); s.W("s03",2,"cota"); s.leer(p,3) if False else None
        s.W("s03",2,"menor",-.2); s.leer(p,3); s.play(v.animate(rate_func=rate_functions.ease_in_cubic).set_value(1),run_time=1.6); par.clear_updaters(); lc.clear_updaters(); ls=mt("s=1",c=MENTA,fs=40).move_to(R.p(1,1.88)); s.play(par.animate.set_color(MENTA),FadeOut(lc),FadeIn(ls),run_time=.4)
        s.en("s03",3,-.05); s.leer(p,4); s.W("s03",3,"exacto",-.1); s.play(Indicate(par,color=MENTA,scale_factor=1.12),run_time=.9)
        # enunciado
        s.en("s04",0,-.65); s.cap(4,*[FadeOut(m) for m in (p,K,nx,la,par,ls)])
        p=panel(r"\textbf{Teorema 3.23} (los racionales tienen huecos)\textbf{.}",r"El conjunto $A=\{x\in\mathbb Q : x^2<2\}$",r"es no vacío y está acotado superiormente en $\mathbb Q$,",r"pero no tiene supremo en $\mathbb Q$.")
        s.play(FadeIn(p),run_time=.3) ; s.leer(p,0)
        R=Regla(y=-1.9,H=1.5,corte=R2,c=.6,U=2.6); K=Regla(y=-1.9,H=1.5,c=.6,U=2.6).marcas(); nx=VGroup(*[mt(str(k),fs=32,c=GRIS).move_to(R.p(k,-.4)) for k in range(-1,4)])
        s.en("s04",1,-.1); s.play(p[1].animate.set_opacity(1),FadeIn(K,nx),run_time=.5)
        # los racionales de cuadrado menor que 2: también los negativos hasta el otro borde
        M=R.marcas();
        def A2():
            o=M[0].copy(); a=o.points.reshape(-1,4,3); o.points=a[a[:,0,0]>R.x(-R2)].reshape(-1,3); return o
        az=A2(); s.W("s04",1,"cuadrado",-.1); s.play(FadeIn(az),run_time=.8)
        C=lista_(); s.W("s04",1,"no",-.2); s.play(p[2].animate.set_opacity(1),FadeIn(C[0],C[1][0]),run_time=.5); s.W("s04",1,"acotado",-.2); s.play(FadeIn(C[1][1]),run_time=.4)
        t=[x for x,y in enumerate(TM[("s04",1)]['palabras']) if y[0]=='pero'][0]; s.hasta(TM[("s04",1)]['t0']+TM[("s04",1)]['palabras'][t][1]-.1); s.leer(p,3); s.play(FadeIn(C[1][2]),run_time=.4)
        s.hasta(s.final-.54); s.play(FadeOut(p,K,nx,az),run_time=.5)

class E3(Escena):
    A="s05";Z="s07";N=5
    def construct(s):
        C=lista_(); s.add(C); S=suelo_(); p=pd(r"\textit{Demostración.} El conjunto no es vacío porque $1\in A$, ya que $1^2=1<2$.",r"Está acotado superiormente por $2$:",r"si hubiera un $x\in A$ con $x>2$, el Lema 3.22 daría $x^2>4>2$, lo que es imposible.")
        s.play(FadeIn(p),FadeIn(S),run_time=.4); s.leer(p,0); s.W("s05",0,"uno",-.2); q=rec(0,0,1,1); l=mt("1",fs=44).move_to(q); s.play(GrowFromPoint(q,P(0)),FadeIn(nudo(1)),run_time=.8); s.play(FadeIn(l),run_time=.3)
        s.W("s05",0,"menor",0); s.play(Create(marca(C,0)),run_time=.6)
        s.en("s05",1,-.1); s.leer(p,1); q2=rec(0,0,2,2,CM,.10); l2=mt("4",c=CM,fs=50).move_to(P(1.6,1.6)); s.play(GrowFromPoint(q2,P(0)),FadeIn(n2:=nudo(2,CM)),run_time=.9); s.play(FadeIn(l2),run_time=.3)
        s.W("s05",1,"si",-.1); s.leer(p,2); s.W("s05",1,"imposible",.1); s.play(Create(marca(C,1)),run_time=.6)
        # supremo
        s.en("s05",2,-.5); s.play(*[FadeOut(m) for m in s.resto(C,S) if m not in [k for k in s.mobjects if isinstance(k,VMobject) and k.get_z_index()==4]],run_time=.4)
        p=pd(r"Supongamos ahora que $A$ tuviera un supremo $s$ en $\mathbb Q$, y veamos que esto lleva a una contradicción.",r"Como $1\in A$ y $s$ es una cota superior, se tiene $s\ge1$, y en particular $s>0$.",r"Por el Teorema 3.20, $s^2$ no es $2$,",r"de modo que hay dos posibilidades, $s^2<2$ o $s^2>2$.")
        s.play(FadeIn(p),run_time=.3); s.leer(p,0); m=marca_s(1.3,"s"); s.W("s05",2,"supremo",-.2); s.play(FadeIn(m),run_time=.4); s.play(m.animate.shift(RIGHT*u*.35),run_time=.9); s.play(m.animate.shift(LEFT*u*.55),run_time=1.1)
        s.en("s05",3,-.05); s.leer(p,1); n1=nudo(1,AZ); s.play(FadeIn(n1),run_time=.3); f=Arrow(P(1)+[0,.35,0],P(2.3)+[0,.35,0],buff=0,color=AZ,stroke_width=5,tip_length=.2); s.W("s05",3,"mayor",-.2); s.play(GrowArrow(f),run_time=.8)
        s.en("s05",4,-.05); s.leer(p,2,FadeOut(f,n1)); s.W("s05",4,"Hay",-.1); s.leer(p,3)
        s.W("s05",4,"menor",-.35); s.play(m.animate.shift(RIGHT*(P(1.2)-m[0].get_center())[0]),run_time=.6); s.W("s05",4,"mayor",-.35); s.play(m.animate.shift(RIGHT*(P(1.7)-m[0].get_center())[0]),run_time=.6)
        # el cuadrado
        s.en("s06",0,-.4); s.play(FadeOut(p),m.animate.shift(RIGHT*(P(1.2)-m[0].get_center())[0]),run_time=.5)
        v=ValueTracker(1.2); q=always_redraw(lambda:rec(0,0,v.get_value(),v.get_value())); ls=always_redraw(lambda:mt("s^2",fs=48).move_to(P(v.get_value()/2,v.get_value()/2)))
        s.W("s06",0,"cuadrado",-.2); qq=rec(0,0,1.2,1.2); s.play(GrowFromPoint(qq,P(0)),run_time=.9); s.remove(qq); s.add(q); s.W("s06",0,"cuadrado.",-.3) if False else None; s.play(FadeIn(ls),run_time=.4)
        vx=2.9; T_=lambda a:P(vx,0)+[0,a*1.6,0]     # termómetro del área
        eje=VGroup(Line(T_(0),T_(2.15),color=GRIS,stroke_width=3),DashedLine(T_(2)+[-1.2,0,0],T_(2)+[1.2,0,0],color=MENTA,stroke_width=3.5)); e2=mt("2",c=MENTA,fs=38).move_to(T_(2)+[1.45,0,0]) if False else mt("2",c=MENTA,fs=38).next_to(eje[1],RIGHT,buff=.12)
        bar=always_redraw(lambda:Rectangle(width=.9,height=max(1.6*min(v.get_value()**2,2.15),.01),stroke_width=0,fill_color=AZ if v.get_value()**2<2 else CM,fill_opacity=.6).move_to(T_(min(v.get_value()**2,2.15)/2))); lb=nota("ÁREA",18,GRIS).next_to(T_(0),DOWN,buff=.2)
        s.en("s06",1,-.2); s.play(FadeIn(eje,e2,lb),FadeIn(bar),run_time=.6)
        s.W("s06",1,"diferencia",-.2); m.add_updater(lambda o:o.shift(RIGHT*(P(v.get_value())-o[0].get_center())[0])); s.play(v.animate.set_value(1.3),run_time=.8); s.play(v.animate.set_value(1.455),run_time=1.0); s.play(v.animate.set_value(1.2),run_time=1.2); m.clear_updaters()
        s.hasta(s.final-.54); s.play(*[FadeOut(k) for k in (q,ls,bar,eje,e2,lb,m,S)],run_time=.5)

class E4(Escena):
    A="s07";Z="s11";N=6
    def construct(s):
        C=lista_("ss-"); s.add(C); S=suelo_(); h=1/6; dj=dibujo(1)
        p=pd(r"Supongamos primero que $s^2<2$.",r"Vamos a encontrar un racional $h>0$ tal que $s+h$ todavía pertenezca a $A$.",r"Pongamos $$h=\frac{2-s^2}{2(2s+1)}.$$")
        Sq=rec(0,0,1,1); ls=mt("s^2",fs=46).move_to(Sq); m=marca_s(1,"s")
        s.play(FadeIn(p,S),run_time=.4); s.leer(p,0,FadeIn(Sq,ls,m,dj)); s.en("s07",1,-.05); s.leer(p,1); s.W("s07",1,"hache",-.1); fl=Arrow(P(1)+[0,.3,0],P(1.36)+[0,.3,0],buff=0,color=ORO,stroke_width=6,tip_length=.18); lf=mt("h?",c=ORO,fs=36).next_to(fl,UP,buff=.08); s.play(GrowArrow(fl),FadeIn(lf),run_time=.7)
        s.en("s07",2,-.05); s.leer(p,2)
        # de dónde sale
        s.en("s08",0,-.3); fx=mt(r'h=\frac{2-s^2}{2(2s+1)}',fs=38).move_to([4.75,1.3,0]); s.play(FadeOut(p,fl,lf),FadeIn(fx),run_time=.6)
        s.W("s08",0,"área",-.4); vx=2.95+.45; vx=3.4
        vaso=VGroup(Line(P(vx,2.06),P(vx)),Line(P(vx),P(vx+1)),Line(P(vx+1),P(vx+1,2.06))).set_color(GRIS).set_stroke(width=3); tope=DashedLine(P(vx-.12,2),P(vx+1.12,2),color=MENTA,stroke_width=3.5); l2=mt("2",c=MENTA,fs=38).next_to(tope,LEFT,buff=.1)
        cp=VGroup(Sq.copy(),ls.copy()); s.play(FadeIn(vaso,tope,l2),cp.animate.shift(P(vx)-O),run_time=.8)
        fal=rec(vx,1,1,1,CM,.16,2); la=mt("2-s^2",c=CM,fs=34).move_to(fal); s.W("s08",0,"falta",-.2); s.play(FadeIn(fal,la),run_time=.5)
        s.W("s08",1,"mitad",-.2); ro=VGroup(*[rec(vx,1+k*h,1,h,ORO,.6,2) for k in range(3)]).set_z_index(3); s.play(la.animate.move_to(P(vx+.5,1.75)),FadeIn(ro),run_time=.8)
        s.W("s08",2,"tira",-.3); y=1.5; dest=[rec(k,y,1,h,ORO,.6,2).set_z_index(3) for k in range(3)]; s.play(LaggedStart(*[Transform(ro[k],dest[k]) for k in range(3)],lag_ratio=.25),run_time=1.8)
        lb=mt("s","+","s","+","1",fs=34)
        for z,x in zip(lb,(.5,1,1.5,2,2.5)): z.move_to(P(x,y+h)+[0,.24,0])
        s.play(FadeIn(lb),run_time=.4); s.W("s08",2,"hache",-.2); lh=mt("h",c=ORO,fs=36).next_to(ro[0],LEFT,buff=.12); s.play(FadeIn(lh),run_time=.4)
        s.play(Indicate(fx,color=ORO,scale_factor=1.06),run_time=.9)
        s.W("s08",3,"menor",-.3); hu=mt("h<1",c=ORO,fs=38).move_to([4.75,.15,0]); s.play(FadeIn(hu),run_time=.5)
        d1=rec(0,1,1,h,ORO,.6,2).set_z_index(3); d2=rec(1,0,h,1,ORO,.6,2).set_z_index(3)
        s.W("s08",4,"largo",0); s.play(FadeOut(lb,lh),run_time=.3); s.W("s08",4,"arriba",-.6); s.play(ro[0].animate.move_to(d1),run_time=.8); s.W("s08",4,"costado",-.8); s.play(Transform(ro[1],d2,path_arc=-PI/3),run_time=.9)
        esq=rec(2,y,h,h,ORO,.6,2).set_z_index(3); res=rec(2+h,y,1-h,h,ORO,.6,2).set_z_index(3); s.remove(ro,*ro); s.add(ro[0],ro[1],esq,res)
        s.W("s08",5,"esquina",-.6); s.play(esq.animate.move_to(rec(1,1,h,h)),run_time=1); s.W("s08",5,"sobra",-.2); so=tx("sobra",fs=30,c=ORO).next_to(res,UP,buff=.1); s.play(FadeIn(so),Indicate(res,color=ORO,scale_factor=1.06),run_time=.8)
        # lectura de las desigualdades
        cr=VGroup(ro[0],ro[1],esq); s.en("s09",0,-.6); s.play(FadeOut(vaso,tope,l2,cp,fal,la,fx,hu,so,res),run_time=.5)
        p=pd(r"Como $0<h<1$, se tiene $h^2<h$,",r"de modo que $$(s+h)^2=s^2+2sh+h^2$$ $$<s^2+h(2s+1)=\frac{s^2+2}2,$$",r"que es menor que $2$.",r"Así que $s+h\in A$, y $s+h>s$, lo que es imposible si $s$ es una cota superior de $A$.")
        s.play(FadeIn(p),run_time=.3); s.leer(p,0); s.play(Indicate(esq,color=CM,scale_factor=1.7),run_time=.9)
        s.en("s09",1,-.05); s.leer(p,1); s.W("s09",1,"cuadrado",0); s.play(VGroup(Sq,cr).animate.set_stroke(width=5),run_time=.4); s.play(VGroup(Sq,cr).animate.set_stroke(width=2),run_time=.4)
        s.W("s09",1,"vez",-.1); s.leer(p,2); s.en("s09",2,-.05); m2=marca_s(1+h,"s+h",ORO,.32); s.leer(p,3,m[1].animate.shift(LEFT*.3),FadeIn(m2,shift=RIGHT*u*h))
        s.W("s09",2,"imposible",-.1); s.play(Indicate(m2[1],color=CM,scale_factor=1.3),run_time=.9)
        # el camino hasta dos
        s.en("s10",0,-.4); niv=[rec(vx,1,1,h,ORO,.6,2),rec(vx,1+h,1,h,ORO,.6,2),rec(vx,1+2*h,1,h*h,ORO,.6,2)]; s.play(FadeOut(p),FadeIn(vaso,tope,l2,cp,fal),run_time=.5); s.play(*[TransformFromCopy(a,b) for a,b in zip(cr,niv)],run_time=1)
        s.W("s10",0,"mitad",-.4); mi=DashedLine(P(vx-.12,1.5),P(vx+1.12,1.5),color=PAPEL,stroke_width=3); lm=mt(r"\frac{s^2+2}2",fs=36).next_to(mi,RIGHT,buff=.15); s.play(Create(mi),FadeIn(lm),run_time=.6)
        s.W("s10",0,"seguía",-.2); s.play(Indicate(m2,color=ORO,scale_factor=1.25),run_time=.9); s.fin(C,*[k for k in C.m if k is not None])

class E5(Escena):
    A="s11";Z="s14";N=7
    def construct(s):
        C=lista_("ss-"); s.add(C); S=suelo_(); H=.5; dj=dibujo(2)
        p=pd(r"Supongamos ahora que $s^2>2$.",r"Vamos a encontrar un racional $h>0$ tal que $s-h$ todavía sea una cota superior de $A$.",r"Pongamos $$h=\frac{s^2-2}{2s}.$$")
        Sq=rec(0,0,2,2,AZ,.30); ls=mt("s^2",fs=52).move_to(P(.75,.75)); m=marca_s(2,"s")
        s.play(FadeIn(p,S),run_time=.4); s.leer(p,0,FadeIn(Sq,ls,m,dj)); s.en("s11",1,-.05); s.leer(p,1); s.W("s11",1,"hache",-.1); fl=Arrow(P(2)+[0,.3,0],P(1.55)+[0,.3,0],buff=0,color=ORO,stroke_width=6,tip_length=.18); lf=mt("h?",c=ORO,fs=36).next_to(fl,UP,buff=.08); s.play(GrowArrow(fl),FadeIn(lf),run_time=.7)
        s.en("s11",2,-.05); s.leer(p,2)
        s.en("s12",0,-.3); fx=mt(r'h=\frac{s^2-2}{2s}',fs=40).move_to([4.75,1.3,0]); s.play(FadeOut(p,fl,lf),FadeIn(fx),run_time=.6)
        td=rec(1.5,0,H,2,ORO,.45).set_z_index(3); ta=rec(0,1.5,2,H,ORO,.45).set_z_index(3); s.W("s12",0,"dos",-.2); s.play(GrowFromEdge(td,RIGHT),run_time=.8); s.play(GrowFromEdge(ta,UP),run_time=.8)
        lt=VGroup(mt("h",c=ORO,fs=36).next_to(ta,LEFT,buff=.1),mt("s",fs=36).move_to(P(1.75,.75)),mt("s",fs=36).move_to(P(.75,1.75))).set_z_index(6); s.play(FadeIn(lt),run_time=.4)
        s.W("s12",1,"justo",-.3); f3=mt(r"2sh=s^2-2",fs=40).move_to([4.75,.1,0]); s.play(FadeIn(f3),run_time=.6)
        s.en("s12",2,.1); q=mt("2\\,?",c=MENTA,fs=70).move_to(P(.75,.75)); s.play(FadeOut(ls),FadeIn(q),run_time=.6)
        s.en("s12",3,.0); cr=rec(1.5,1.5,H,H,CM,.65,4).set_z_index(5); s.W("s12",3,"cruzan",-.3); s.play(FadeIn(cr,scale=1.2),run_time=.5); s.play(Indicate(cr,color=CM,scale_factor=1.15),run_time=.8)
        s.W("s12",3,"solo",-.9); Q15=rec(0,0,1.5,1.5,AZ,.3); tb=rec(0,1.5,1.5,H,ORO,.45).set_z_index(3); s.remove(Sq,ta); s.add(Q15,tb); x1=3.0
        s.play(td.animate.move_to(rec(x1,0,H,2)),cr.animate.move_to(rec(x1,1.5,H,H)),FadeOut(lt),run_time=1.2); g=.62
        s.play(Transform(tb,rec(x1+g,0,H,1.5,ORO,.45).set_z_index(3),path_arc=-PI/3),run_time=1.2)
        hu=DashedVMobject(Rectangle(width=H*u,height=H*u,stroke_color=CM,stroke_width=4),num_dashes=22).move_to(P(x1+g+.25,1.75)).set_z_index(5); s.play(FadeIn(hu),run_time=.4)
        s.W("s12",4,"dos",-.2); ld=mt("2",fs=64,c=MENTA).move_to(P(.62,.62)); s.play(ReplacementTransform(q,ld),run_time=.4); eq=rec(1,1,H,H,CM,.6,3).set_z_index(5); le=mt("h^2",fs=34).move_to(eq).set_z_index(6)
        s.W("s12",4,"más",0); s.play(hu.animate.move_to(eq),run_time=.8); s.remove(hu); s.add(eq); s.play(FadeIn(le),run_time=.4)
        # lectura
        s.en("s13",0,-.6); s.play(FadeOut(td,tb,cr,fx,f3),run_time=.5)
        p=pd(r"$(s-h)^2=s^2-2sh+h^2=2+h^2>2.$",r"Si hubiera un $x\in A$ con $x>s-h$, el Lema 3.22 daría $x^2>(s-h)^2>2$,",r"lo que contradice que $x\in A$.",r"Así que $s-h$ es una cota superior menor que $s$.",r"Esto contradice que $s$ sea el supremo.",r"Las dos posibilidades llevan a una contradicción, y concluimos que $A$ no tiene supremo en $\mathbb Q$. $\blacksquare$")
        s.play(FadeIn(p),run_time=.3); s.leer(p,0); s.W("s13",0,"más",-.1); s.play(Indicate(eq,color=CM,scale_factor=1.2),run_time=.9)
        s.en("s13",1,-.05); s.leer(p,1); s.W("s13",1,"mayor",-.1); xx=VGroup(DashedVMobject(rec(0,0,1.72,1.72,GRIS,0,3),num_dashes=60),mt("x",c=GRIS,fs=36).next_to(P(1.72),UP,buff=.12).shift(RIGHT*.2)).set_z_index(7); s.play(FadeIn(xx),run_time=.6); s.W("s13",1,"lo",-.1); s.leer(p,2,FadeOut(xx))
        s.en("s13",2,-.05); m4=marca_s(1.5,"s-h",ORO,-.2); s.leer(p,3,FadeIn(m4,shift=LEFT*u*H)); s.W("s13",2,"Esto",-.1); s.leer(p,4); s.play(Indicate(m[1],color=CM,scale_factor=1.4),run_time=.8)
        s.en("s13",3,-.05); s.leer(p,5); s.W("s13",3,"no",-.1); s.play(Create(marca(C,2)),run_time=.7); s.fin()

class E6(Escena):
    A="s14";N=8
    def construct(s):
        g=Regla(U=9,c=R2,y=-1.6,H=1.7,B0=32,corte=R2); K=g.marcas(); gl=VGroup(*[mt(l,fs=36,c=GRIS).move_to(g.p(v,-.45)) for v,l in ((1,"1"),(2,"2"))]); s.play(FadeIn(K,gl),run_time=.4)
        sig=lambda a:a+(2-a*a)/(2*(2*a+1)) if a*a<2 else (a*a+2)/(2*a); D=VGroup()
        def baile(v,col,n,rt):
            d=Dot(g.p(v),radius=.12,color=col).set_z_index(8); D.add(d); s.play(FadeIn(d,scale=1.6),run_time=.25)
            for _ in range(n):
                w=sig(v); ar=ArcBetweenPoints(g.p(v,.05),g.p(w,.05),angle=-PI*.6 if w>v else PI*.6,color=col,stroke_width=4); e=Dot(g.p(w),radius=.10,color=col).set_z_index(8); D.add(ar,e); s.play(Create(ar),FadeIn(e),run_time=rt); v=w
        s.W("s14",0,"subir",-.9); baile(1,ORO,4,.4); s.W("s14",0,"bajar",-.8); baile(2,CM,2,.55)
        s.en("s14",1,-.1); fr=tx(r"El conjunto termina, pero no termina en ninguna parte de $\mathbb Q$.",fs=38).move_to([0,1.45,0]); s.play(FadeIn(fr),run_time=.6)
        s.en("s14",2,-.1); s.play(FadeOut(D,fr),run_time=.5); s.W("s14",2,"borde",-.3); b=DashedLine(g.p(R2,-.2),g.p(R2,2.2),color=ORO,stroke_width=5); s.play(Create(b),run_time=.9)
        s.W("s14",2,"número",-.3); q=mt("?",c=ORO,fs=64).move_to(g.p(R2,2.6)); s.play(FadeIn(q,scale=1.4),run_time=.5)
        s.W("s14",3,"cortaduras",-.4); si=mt(r"\{q\in\mathbb Q: q<0\ \text{o}\ q^2<2\}",c=AZ,fs=46).move_to([-3.4,1.4,0]); s.play(K[0].animate.set_stroke(width=3.4),FadeIn(si),run_time=.8)
        s.hasta(TM[("s14",3)]['t1']+1.6); s.fin_=True
        t=Text("Análisis in extenso",font="Lora",font_size=46,color=PAPEL,weight=MEDIUM); L=emblema(1.15)
        c=Group(L,t,nota("VOLUMEN I   ·   A. PEÑA",22,ORO),nota("Narración con la voz sintética de Matemática Abierta. Animación en Manim.",18),nota("Música de apertura: «Simple Piano Logo», de _MC5_ (CC BY 4.0), adaptada.",18)).arrange(DOWN,buff=.36)
        s.play(*[FadeOut(k) for k in s.mobjects],run_time=.6); s.play(FadeIn(c),run_time=.8); s.hasta(s.final-.7); s.play(FadeOut(c),run_time=.62)
