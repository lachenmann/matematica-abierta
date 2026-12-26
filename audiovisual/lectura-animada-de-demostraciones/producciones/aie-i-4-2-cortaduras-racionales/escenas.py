import os,sys; sys.path.insert(0,os.environ.get("KIT_SCRIPTS","../../herramientas"))
from visual_ma import *
def rot(R,v,lab,col=AZ,dy=-.45,fs=42):
    return mt(lab,c=col,fs=fs).move_to(R.p(v,dy)).align_to(R.p(v,dy+.17),UP)
RS=r"r^{\ast}"
SETR=r"r^{\ast}=\{q\in\mathbb Q: q<r\}"
def etq(R): return mt(SETR,c=AZ,fs=38).move_to([-3.6,YE,0])
def etg(R): return mt(r"q\ge r",c=GRIS,fs=38).move_to([4.6,YE,0])
def doble():
    'La figura 4.1 del libro: arriba, r*; abajo, el conjunto que incluye a r'
    kw=dict(H=.8,corte=1.5); A=Regla(y=-.72,**kw); B=Regla(y=-2.42,cerrado=True,**kw)
    return [VGroup(A.marcas(),rot(A,1.5,"r",PAPEL),mt(SETR,c=AZ,fs=36).move_to([-3.6,.4,0]),A.aro(1.5)),
            VGroup(B.marcas(),rot(B,1.5,"r",PAPEL),mt(r"\{q\in\mathbb Q: q\le r\}",c=AZ,fs=36).move_to([-3.6,-1.3,0]),B.aro(1.5,True))]
class E1(Pieza):
    A="s01";Z="s06"
    def construct(s):
        t3=mt(r"r^{\ast}=\{q\in\mathbb Q: q<r\}",c=AZUL,fs=60).move_to([0,.45,0]); t2=nota("PROPOSICIÓN 4.2",24,ORO).move_to([0,1.3,0])
        R=Regla(); K=R.marcas()
        s.play(FadeIn(t2,shift=UP*.09),run_time=1.0); s.en('s01',0,2.4); s.play(Write(t3),run_time=1.24)
        s.en("s01",1,2); s.play(FadeIn(K[1]),run_time=2)
        s.en("s02",0,-.6); s.play(FadeOut(t2,t3),run_time=.8)
        n=VGroup(*[mt(str(i),fs=42).move_to(R.p(i,-.42)) for i in range(0,4)])
        s.play(LaggedStart(*[FadeIn(q,shift=UP*.1) for q in n],lag_ratio=.3),run_time=1.6)
        s.en("s02",1,1.6)
        fr=VGroup()
        for a,b in [(1,2),(3,2),(5,2),(1,3),(2,3),(4,3),(5,3),(1,4),(7,4),(9,4)]:
            h=min(1,(1/b)**.75)-(1/R.B0)**.75; h*=R.H/(1-(1/R.B0)**.75)
            fr.add(mt(rf"\tfrac{{{a}}}{{{b}}}",fs=42).next_to(R.p(a/b,h),UP,buff=.08))
        s.play(LaggedStart(*[FadeIn(q,shift=UP*.15) for q in fr],lag_ratio=.12),run_time=2.4)
        # acercamiento: entre dos marcas siempre hay más
        s.en("s02",2,.2); s.play(FadeOut(fr),FadeOut(n),run_time=.6)
        z=ValueTracker(0); K0=K[1]; L=VGroup(K[1].copy()); s.remove(*L.submobjects); s.remove(K0); K=L; s.add(K)
        def up(m):
            v=z.get_value(); e=3.3*6**v; m.become(VGroup(anclada(R.x(1),e/6,6,v,corte=False)[1]))
        K.add_updater(up); s.play(z.animate.set_value(1),run_time=3.2,rate_func=smooth)
        s.play(z.animate.set_value(0),run_time=3,rate_func=smooth); K.clear_updaters()
        # definición
        caja=Line([-6.32,1.93,0],[-6.32,-.1,0],color=AZUL,stroke_width=5)
        d=VGroup(nota("DEFINICIÓN 4.1 · CORTADURA",21,ORO),tx(r"\mbox{Una \textit{cortadura} es un subconjunto $\alpha\subseteq\mathbb Q$ con las tres propiedades siguientes:}",fs=29),
          tx(r"1.\enspace $\alpha$ no es vacío y $\alpha\neq\mathbb Q$;",fs=29),tx(r"2.\enspace si $p\in\alpha$ y $q<p$, entonces $q\in\alpha$;",fs=29),
          tx(r"3.\enspace $\alpha$ no tiene máximo: para cada $p\in\alpha$ existe un $r\in\alpha$ con $p<r$.",fs=29))
        d.arrange(DOWN,buff=.15,aligned_edge=LEFT); d[2:].shift(RIGHT*.5); d.align_to([-6.05,0,0],LEFT).align_to([0,1.93,0],UP)
        for q in d[2:]: q.set_opacity(.15)
        s.en("s03",0,-.5); s.cap(2,FadeIn(caja),FadeIn(d),rt=.8)
        c=2**.5; Ra=Regla(corte=c); K2=Ra.marcas(); al=mt(r"\alpha",c=AZ,fs=48).move_to([-3.6,YE-.08,0])
        s.play(FadeOut(K),FadeIn(K2),FadeIn(al),run_time=1.2)
        s.en("s03",1); s.leer(d,2)
        f1=Arrow(Ra.p(.3,-1.05),Ra.p(.3,-.12),color=AZ,buff=0,stroke_width=5); f2=Arrow(Ra.p(2.4,-1.05),Ra.p(2.4,-.12),color=GR,buff=0,stroke_width=5)
        l1=tx("hay algo adentro",c=AZ,fs=30).next_to(f1,DOWN,buff=.08); l2=tx("hay algo afuera",c=GRIS,fs=30).next_to(f2,DOWN,buff=.08)
        s.play(GrowArrow(f1),FadeIn(l1),run_time=.8); s.en("s03",1,2.4); s.play(GrowArrow(f2),FadeIn(l2),run_time=.8)
        s.en("s03",2,-.35); s.play(FadeOut(f1,f2,l1,l2),run_time=.35); s.leer(d,3,FadeIn(Ra.pto(1.05,"p",CP)))
        P=s.mobjects[-1]; s.en("s03",2,1.8); Q=Ra.pto(.3,"q",CQ); s.play(FadeIn(Q),run_time=.4)
        fl=Arrow(Ra.p(1.0,-.95),Ra.p(-.4,-.95),color=AZ,buff=0,stroke_width=5); s.play(GrowArrow(fl),run_time=1)
        s.en("s03",3,-.35); s.play(FadeOut(fl,Q),run_time=.35); s.leer(d,4)
        s.en("s03",3,3.6); rr=Ra.pto(1.28,"r",AZ); s.play(FadeIn(rr,shift=RIGHT*.4),run_time=.8)
        # el conjunto de todas las cortaduras: el corte recorre la regla
        s.en("s03",4,-.4); rl=VGroup(tx(r"El conjunto de todas las cortaduras se denota $\mathbb R$,",fs=36),tx(r"y sus elementos se llaman \textit{números reales}.",fs=36)).arrange(DOWN,buff=.22,aligned_edge=LEFT).align_to([-6.05,0,0],LEFT).align_to([0,1.25,0],UP)
        rl[1].set_opacity(.15); s.play(FadeOut(d[1:],rr,P),FadeIn(rl[0]),run_time=.6)
        cv=ValueTracker(c); s.remove(*K2.submobjects,K2); KV=always_redraw(lambda:VGroup(*Regla(corte=cv.get_value()).marcas())); s.add(KV)
        s.play(cv.animate.set_value(.35),run_time=1.5); s.play(cv.animate.set_value(2.6),run_time=1.7)
        s.pal("s03",4,"y"); s.play(rl[1].animate.set_opacity(1),cv.animate.set_value(c),run_time=1.5); KV.clear_updaters(); K2=KV
        # proposición
        s.en("s04",0,-.6); s.play(FadeOut(caja,d[0],al,rl),run_time=.6)
        pr=VGroup(nota("PROPOSICIÓN 4.2 · CORTADURAS RACIONALES",21,ORO),tx(r"Para cada $r\in\mathbb Q$, el conjunto $r^{\ast}=\{q\in\mathbb Q : q<r\}$ es una cortadura.",fs=36)).arrange(DOWN,buff=.3,aligned_edge=LEFT)
        ba=Line(UP*.6,DOWN*.6,color=AZUL,stroke_width=5); pg=VGroup(ba,pr).arrange(RIGHT,buff=.27).align_to([-6.35,0,0],LEFT).set_y(1.2)
        R=Regla(corte=1.5); K=R.marcas(); G=Regla().marcas()
        s.cap(3,FadeIn(pg),FadeOut(K2),FadeIn(G),rt=.8)
        ao=R.aro(1.5); lr=rot(R,1.5,"r",PAPEL)
        s.en("s04",1,.5); s.play(FadeIn(ao,scale=2),FadeIn(lr),run_time=.7)
        s.en("s04",1,3); eq=etq(R); s.play(FadeOut(G),FadeIn(K),run_time=1.4); s.play(FadeIn(eq),run_time=.8)
        s.en("s04",2,1); s.play(Indicate(K[0],scale_factor=1.0,color=PAPEL),run_time=1.4)
        s.en("s04",3); s.play(ao.animate.scale(1.7),run_time=.6); s.play(ao.animate.scale(1/1.7),run_time=.6)
        # demostración
        s.en("s05",0,-.6); s.play(FadeOut(pg),run_time=.5)
        p=panel(r"\textit{Demostración.}",r"Hay que comprobar las tres condiciones de la Definición~4.1: que $r^{\ast}$ no sea vacío ni sea todo $\mathbb Q$, que esté cerrado hacia abajo y que no tenga máximo.",r"La primera tiene dos partes, y las veremos por separado.")
        s.play(FadeIn(p),run_time=.5); s.leer(p,0,rt=.3); s.en("s05",1); s.leer(p,1)
        C=lista()
        s.en("s05",1,3.8); s.play(FadeIn(C[0],C[1][0]),run_time=.6); s.en("s05",1,5.8); s.play(FadeIn(C[1][1]),run_time=.6)
        s.en("s05",1,8.2); s.play(FadeIn(C[1][2]),run_time=.6); s.en("s05",1,10.4); s.play(FadeIn(C[1][3]),run_time=.6)
        s.en("s05",2); s.leer(p,2); ma=SurroundingRectangle(VGroup(C[1][0],C[1][1]),color=ORO,buff=.14,stroke_width=3,corner_radius=.08)
        s.play(Create(ma),run_time=.9); s.hasta(s.final-.5); s.cap(4,FadeOut(p,ma),rt=.45)
def fondo(s,est,R=None):
    R=R or Regla(corte=1.5); K=R.marcas(); ao=R.aro(1.5); lr=rot(R,1.5,"r",PAPEL); eq=etq(R); C=lista(est=est)
    s.add(K,ao,lr,eq,C); return R,K,ao,lr,eq,C
class E2(Pieza):
    A="s06";Z="s10";N=4
    def construct(s):
        R,K,ao,lr,eq,C=fondo(s,"----")
        p=panel(r"\textit{No es vacío.}",r"Como $0<1$, al sumar $r-1$ a ambos lados se obtiene $r-1<r$, por la Proposición 3.9.",r"Por lo tanto, $r-1$ cumple la condición que define $r^{\ast}$ y pertenece a él.",r"Cualquier racional menor que $r$ habría servido; $r-1$ es simplemente uno que se escribe sin hacer cuentas.")
        s.play(FadeIn(p),run_time=.4); s.leer(p,0,rt=.3); s.en("s06",1); s.leer(p,1)
        s.en("s06",2); s.leer(p,2); x=R.pto(.5,"r-1",CM); s.play(FadeIn(x,scale=1.5),run_time=.7)
        s.en("s06",3); s.leer(p,3)
        otros=VGroup(*[Dot(R.p(v),radius=.09,color=CP).set_z_index(5) for v in (-.667,-.25,.2,.8,1,1.333)])
        s.play(LaggedStart(*[FadeIn(o,scale=2) for o in otros],lag_ratio=.25),run_time=2); s.en("s06",3,3.2); s.play(FadeOut(otros),run_time=.6); s.play(Indicate(x,color=CM),run_time=1)
        s.en("s07",0,-.7); s.play(FadeOut(p,x,eq),run_time=.6)
        f=VGroup(mt("0","<","1",fs=60),mt("0","+(r-1)","<","1","+(r-1)",fs=60),mt("r-1","<","r",fs=60)).move_to([0,YF,0])
        s.play(FadeIn(f[0]),run_time=.6); s.en("s07",0,1.6); s.play(TransformMatchingTex(f[0],f[1]),run_time=1.4)
        yb=R.H+.3
        def barra(a):
            l=Line(R.p(a,yb),R.p(a+1,yb),color=CM,stroke_width=7); return VGroup(l,DashedLine(R.p(a,yb),R.p(a,.1),color=CM,stroke_width=3),DashedLine(R.p(a+1,yb),R.p(a+1,.1),color=CM,stroke_width=3),Dot(R.p(a,yb),color=CM),Dot(R.p(a+1,yb),color=CM))
        b=barra(0); z=mt("0",c=CM,fs=42).move_to(R.p(0,-.42)); u=mt("1",c=CM,fs=42).move_to(R.p(1,-.42))
        s.en("s07",1); s.play(FadeIn(b[1],b[3],z),run_time=.6); s.play(FadeIn(b[0],b[2],b[4],u),run_time=.6)
        s.en("s07",1,2.6); fl=Arrow(R.p(.35,yb+.35),R.p(.95,yb+.35),color=CM,buff=0,stroke_width=5); lf=mt("+(r-1)",c=CM,fs=38).next_to(fl,UP,buff=.05)
        s.play(FadeIn(fl,lf),run_time=.4)
        s.play(b.animate.shift(RIGHT*.5*R.U),fl.animate.shift(RIGHT*.5*R.U*.5),lf.animate.shift(RIGHT*.5*R.U*.5),run_time=2.6)
        s.en("s07",2); x=R.pto(.5,"r-1",CM); s.play(FadeIn(x),FadeOut(z,u,fl,lf),TransformMatchingTex(f[1],f[2]),run_time=1)
        s.en("s07",3); pe=mt(r"r-1\in r^{\ast}",c=CM,fs=60).move_to(f[2]); s.play(FadeOut(b),f[2].animate.shift(LEFT*2.2),FadeIn(pe.shift(RIGHT*2.2)),run_time=.9)
        s.en("s07",3,3.4); v=marca(C,0); s.play(Create(v),run_time=.6)
        s.en("s08",0,-.6); s.cap(5,FadeOut(f[2],pe),FadeIn(eq),x.animate.set_opacity(.45))
        p=panel(r"\textit{No es todo $\mathbb Q$.}",r"El propio $r$ no está en $r^{\ast}$, porque ningún racional es menor que sí mismo.",r"Más aún, ningún racional $q\ge r$ está en $r^{\ast}$, de modo que lo que queda fuera es la semirrecta $\{q\in\mathbb Q : q\ge r\}$, la parte gris de la figura.")
        s.play(FadeIn(p),run_time=.4); s.leer(p,0,rt=.3); s.en("s08",1); s.leer(p,1); s.play(ao.animate.scale(1.7),run_time=.6); s.play(ao.animate.scale(1/1.7),run_time=.6)
        s.en("s08",2); s.leer(p,2); s.en("s08",2,5); eg=etg(R); s.play(FadeIn(eg),Indicate(K[1],scale_factor=1,color=TI),run_time=1.8)
        s.en("s09",0,-.6); s.play(FadeOut(p),run_time=.5)
        g=mt("r","<","r",fs=64).move_to([0,YF,0]); ta=Line(g.get_corner(DL)+[-.1,-.1,0],g.get_corner(UR)+[.1,.1,0],color=CM,stroke_width=6)
        s.en("s09",0,3); s.play(FadeIn(g),run_time=.6); s.play(Create(ta),run_time=.5); no=mt(r"r\notin r^{\ast}",c=PAPEL,fs=64).move_to([2.2,YF,0])
        s.play(VGroup(g,ta).animate.shift(LEFT*2.2),FadeIn(no),run_time=.8)
        s.en("s09",1); v2=marca(C,1); s.play(Create(v2),run_time=.6)
        s.en("s09",1,2.6); l1=tx("adentro",c=AZ,fs=30).move_to(R.p(.5,-.93)); l2=tx("afuera",c=GRIS,fs=30).move_to(R.p(1.5,-.93)).shift(RIGHT*.6)
        s.play(FadeIn(l1),x.animate.set_opacity(1),run_time=.5); s.en("s09",1,3.9); s.play(FadeIn(l2),run_time=.5)
        s.hasta(s.final-.6); s.cap(6,FadeOut(g,ta,no,l1,l2,x,eg),rt=.55)
class E3(Pieza):
    A="s10";Z="s12";N=6
    def construct(s):
        R,K,ao,lr,eq,C=fondo(s,"ss--")
        p=panel(r"\textit{Es cerrado hacia abajo.}",r"Sea $p\in r^{\ast}$, es decir, $p<r$, y sea $q<p$.",r"De $q<p$ y $p<r$ se sigue $q<r$, porque el orden es transitivo (Proposición 3.9), así que $q\in r^{\ast}$.")
        s.play(FadeIn(p),run_time=.4); s.leer(p,0,rt=.3); s.en("s10",1); s.leer(p,1); P=R.pto(.9,"p",CP);Q=R.pto(.1,"q",CQ)
        s.play(FadeIn(P,scale=1.5),run_time=.6); s.en("s10",1,3.7); s.play(FadeIn(Q,scale=1.5),run_time=.6)
        s.en("s10",2); s.leer(p,2,FadeOut(eq)); a1=R.arco(.1,.9,CQ,"q<p"); a2=R.arco(.9,1.5,CP,"p<r"); s.play(Create(a1[0]),FadeIn(a1[1]),run_time=.8); s.en("s10",2,1.7); s.play(Create(a2[0]),FadeIn(a2[1]),run_time=.8)
        s.en("s10",2,3.8); a3=R.arco(.1,1.5,AZ,"q<r",ang=-1.0); s.play(FadeOut(a1[1],a2[1]),a1[0].animate.set_stroke(opacity=.35),a2[0].animate.set_stroke(opacity=.35),Create(a3[0]),FadeIn(a3[1]),run_time=1.1)
        s.en("s11",0,-.6); s.play(FadeOut(p,a1[0],a2[0],a3,Q),FadeIn(eq),run_time=.5)
        f=mt("q","<","p","<","r",fs=64).move_to([0,YF,0]); f[0].set_color(CQ);f[2].set_color(CP);f[4].set_color(PAPEL)
        t=ValueTracker(.9); s.remove(P)
        def pm(): return R.pto(t.get_value(),"p",CP)
        def izq():
            v=t.get_value(); S=Regla(corte=v,cerrado=False); m=S.marcas(az=AZUL)[0]; m.set_stroke(width=4.2).set_z_index(1)
            ar=Arrow(R.p(v,-1.05),np.array([-7,R.y-1.05,0]),color=PAPEL,buff=0,stroke_width=6,max_tip_length_to_length_ratio=.05,tip_length=.25); return VGroup(m,ar)
        P=always_redraw(pm); s.add(P); s.play(FadeIn(f),run_time=.6)
        s.en("s11",1,-.1); I=izq(); s.play(FadeIn(I),run_time=.9); s.remove(I); I=always_redraw(izq); s.add(I)
        s.en("s11",1,2.5); c=mt(r"\Longrightarrow\ q\in r^{\ast}",c=AZ,fs=64).move_to([2.6,YF,0]); s.play(f.animate.shift(LEFT*2.2),FadeIn(c),run_time=.8)
        s.en("s11",2); s.play(t.animate.set_value(-.2),run_time=1.7); s.play(t.animate.set_value(1.4),run_time=2.2); s.play(t.animate.set_value(.6),run_time=1.2)
        v=marca(C,2); s.play(Create(v),run_time=.5); P.clear_updaters();I.clear_updaters()
        s.hasta(s.final-.6); s.cap(7,FadeOut(P,I,f,c),rt=.55)
class E4(Pieza):
    A="s12";Z="s13";N=7
    def construct(s):
        R,K,ao,lr,eq,C=fondo(s,"sss-")
        p=panel(r"\textit{No tiene máximo.}",r"Esta es la condición que separa a $r^{\ast}$ del conjunto de la parte inferior de la figura.",r"Sea $p\in r^{\ast}$.",r"Hay que encontrar un elemento de $r^{\ast}$ mayor que $p$.",r"El candidato es el punto medio $m=\frac{p+r}2$.")
        s.play(FadeIn(p),run_time=.4); s.leer(p,0,rt=.3); s.en("s12",1,-.3); ar,ab=doble(); una=VGroup(K,lr,eq,ao)
        s.play(p[1].animate.set_opacity(1),p[2:].animate.set_opacity(0),FadeOut(una),FadeIn(ar),run_time=.7)
        s.pal("s12",1,"conjunto"); s.play(FadeIn(ab),run_time=.7); s.play(ar[3].animate.scale(1.6),ab[3].animate.scale(1.6),run_time=.5); s.play(ar[3].animate.scale(1/1.6),ab[3].animate.scale(1/1.6),run_time=.5)
        s.hasta(TM[("s12",1)]['t1']-.1); s.play(FadeOut(ar,ab),FadeIn(una),p[2:].animate.set_opacity(.15),run_time=.55)
        P=R.pto(-.3,"p",CP); s.en("s12",2); s.leer(p,2,FadeIn(P,scale=1.5)); s.en("s12",3); s.leer(p,3)
        qq=mt("?",c=CM,fs=60).move_to(R.p(0,R.H+.4)); s.play(FadeIn(qq),FadeOut(eq),run_time=.4); s.play(qq.animate.move_to(R.p(1.2,R.H+.4)),run_time=2)
        s.en("s12",4); M=R.pto(.6,"m",CM); s.leer(p,4,FadeOut(qq)); s.play(FadeIn(M,scale=1.6),run_time=.7)
        def br(a,b,c,l):
            y=R.H+.3; L=DoubleArrow(R.p(a,y),R.p(b,y),buff=.06,color=c,stroke_width=4,tip_length=.2); return VGroup(L,mt(l,c=c,fs=40).next_to(L,UP,buff=.1))
        h=r"\tfrac{r-p}{2}"; b1=br(-.3,.6,CP,h);b2=br(.6,1.5,CM,h); s.play(FadeIn(b1,b2),run_time=.8)
        s.en("s12",5,-.6); s.play(FadeOut(p),run_time=.45)
        p=panel(r"Como $p<r$, la Proposición 3.19 dice que $m$ es racional y que $p<m<r$.",r"La desigualdad $m<r$ dice que $m\in r^{\ast}$, y la desigualdad $p<m$ dice que $m$ supera a $p$.",r"Por lo tanto, ningún elemento de $r^{\ast}$ es su máximo.")
        s.play(FadeIn(p),run_time=.35); s.leer(p,0)
        s.en("s12",6); s.leer(p,1); a=R.arco(.6,1.5,CM,"m<r");b=R.arco(-.3,.6,CP,"p<m"); s.play(FadeOut(b1,b2),run_time=.3); s.play(FadeIn(a),run_time=.5); s.play(Indicate(M,color=CM),run_time=1)
        s.en("s12",6,4.2); s.play(FadeIn(b),run_time=.6)
        s.en("s12",7); s.leer(p,2); s.en("s12",7,2.4); s.play(Create(marca(C,3)),run_time=.6)
        s.hasta(s.final-.6); s.cap(8,FadeOut(p,a,b,P,M),rt=.55)
class E5(Pieza):
    A="s13";Z="s15";N=8
    def construct(s):
        C=lista(est="ssss"); s.add(C); y=YB; X0=3.0
        lu=ValueTracker(np.log2(3.3)); rv=ValueTracker(1.5); xr=ValueTracker((1.5-1.3)*3.3)
        def RR():
            U=2**lu.get_value(); r=rv.get_value(); return Regla(U=U,c=r-xr.get_value()/U,corte=r)
        def KK():
            e=lu.get_value(); u10=np.log2(40)
            if rv.get_value()>1.0001: return RR().marcas()
            if e<u10-1e-9:
                f=(e-np.log2(3.3))/(u10-np.log2(3.3)); return anclada(xr.get_value(),2**e/10,10,f)
            k=int(np.floor(e-u10+1e-9)); f=max(0,e-u10-k); return anclada(X0,4*2**f/2,2,f)
        K=VGroup(KK()); K.add_updater(lambda m:m.become(VGroup(KK())))
        ao=always_redraw(lambda:RR().aro(rv.get_value())); lr=always_redraw(lambda:rot(RR(),rv.get_value(),"r",PAPEL))
        eq0=etq(Regla()); s.add(K,ao,lr,eq0)
        p=panel(r"Por ejemplo, con $r=1$ y $p=\frac9{10}$ el punto medio es $\frac{19}{20}$, y si se repite el paso desde ahí se obtiene $\frac{39}{40}$.",r"Como $r-m=\frac{r-p}2$, en cada paso la distancia a $r$ se reduce a la mitad sin llegar nunca a cero.")
        s.play(FadeIn(p),FadeOut(eq0),run_time=.4); s.leer(p,0,rt=.3)
        s.play(rv.animate.set_value(1),xr.animate.set_value((1-1.3)*3.3),run_time=1.1); uno=mt("r=1",c=AZ,fs=42)
        s.play(lu.animate.set_value(np.log2(40)),xr.animate.set_value(X0),run_time=2.2)
        # sucesión p_n = 1 - 1/(10·2^n)
        N=9; fr=[mt(rf"\frac{{{10*2**n-1}}}{{{10*2**n}}}",fs=38) for n in range(N)]; vis=[ValueTracker(0) for _ in range(N)]
        ca,cb=ManimColor(CP),ManimColor(CM)
        def suc():
            g=VGroup(); q=RR()
            for n in range(N):
                o=vis[n].get_value(); d=2**lu.get_value()/(10*2**n)
                if o<.01 or d>9.5 or d<.06: continue
                col=interpolate_color(cb,ca,float(np.clip(np.log2(d)-1,0,1))); x=X0-d
                g.add(Dot([x,y,0],radius=.11,color=col,fill_opacity=o).set_z_index(6))
                lo=o*float(np.clip((d-.6)/.35,0,1)) if d<4.3 else o*float(np.clip((6-d)/1.2,0,1))
                if lo>.01: g.add(fr[n].copy().set_color(col).set_opacity(lo).scale((1 if d>1.5 else .8)*(1 if n<5 else .82)).move_to([x,y+HR+.42,0]))
            return g
        S=always_redraw(suc); s.add(S)
        lp=mt("p",c=CP,fs=42).move_to([X0-4,y-.45,0]); lm=mt("m",c=CM,fs=42).move_to([X0-2,y-.4,0])
        s.en("s13",0,3.9); un=mt("1",c=PAPEL,fs=48).move_to([X0,y+HR+.42,0]); s.play(vis[0].animate.set_value(1),FadeIn(lp,un),run_time=.6)
        s.en("s13",0,5.6); s.play(vis[1].animate.set_value(1),FadeIn(lm),run_time=.6)
        s.en("s13",0,8.9); s.play(vis[2].animate.set_value(1),run_time=.6)
        s.en("s13",1); s.leer(p,1)
        def br(d,c,yy,l):
            L=DoubleArrow([X0-d,yy,0],[X0,yy,0],buff=0,color=c,stroke_width=4,tip_length=.17); return VGroup(L,mt(l,c=c,fs=34).next_to(L,RIGHT,buff=.15))
        b=[br(4,CP,y-.78,r"r-p=1/10"),br(2,CM,y-1.13,r"r-m=1/20")]
        s.en("s13",1,.9); s.play(FadeIn(b[1]),run_time=.5); s.en("s13",1,3.1); s.play(FadeIn(b[0]),run_time=.5)
        s.en("s14",0,-.6); s.play(FadeOut(p,*b),run_time=.5)
        am={k:tx(rf"ampliación $\times\,{2**k}$",fs=46).move_to([0,YF,0]) for k in range(7)}
        def nn(): return am[int(np.clip(round(lu.get_value()-np.log2(40)),0,6))].copy()
        A=always_redraw(nn); s.play(FadeIn(A),run_time=.5)
        s.en("s14",1,.2); s.play(lu.animate.increment_value(1),run_time=3)
        s.en("s14",1,4.3); s.play(Indicate(lp,color=CP),run_time=.8); s.en("s14",1,6.0); s.play(vis[3].animate.set_value(1),run_time=.6); s.play(Indicate(lm,color=CM),run_time=.8)
        s.en("s14",2); s.play(lu.animate.increment_value(1),run_time=1.7); s.play(vis[4].animate.set_value(1),run_time=.4)
        for v in vis[5:]: v.set_value(1)
        s.en("s14",3,-.1); s.play(lu.animate.increment_value(4),run_time=5,rate_func=linear)
        s.en("s14",4); K.clear_updaters()
        w=mt(r"p\ <\ \frac{p+r}2\ <\ r",fs=52).move_to([0,YF,0]); A.clear_updaters(); s.play(FadeOut(A),run_time=.4); s.play(FadeIn(w),run_time=.7); s.play(Indicate(lm,color=CM),run_time=1)
        s.hasta(s.final-.6)
        for m in (S,ao,lr): m.clear_updaters()
        s.cap(9,FadeOut(S,ao,lr,un,w,lp,lm,K),rt=.55)
class E6(Pieza):
    A="s15";Z=None;N=9
    def construct(s):
        C0=lista(est="ssss"); s.add(C0)
        R=Regla(corte=1.5,cerrado=True); K=R.marcas(); ao=R.aro(1.5,True); lr=rot(R,1.5,"r",PAPEL); SL=r"\{q\in\mathbb Q: q\le r\}"
        eq=mt(SL,c=AZ,fs=38).move_to([-3.6,YE,0]); C=lista(nombre=r"q\le r")
        p=panel(r"El conjunto $\{q\in\mathbb Q : q\le r\}$ de la parte inferior de la figura cumple la primera y la segunda condición.",r"No es vacío, porque contiene a $r$.",r"No es todo $\mathbb Q$, porque no contiene a $r+1$.",r"Es cerrado hacia abajo, porque de $q<p$ y $p\le r$ se sigue $q\le r$.",r"Pero falla la tercera, porque $r$ es su máximo.",r"Es la opción que, como vimos antes de la definición, la tercera condición deja fuera para que cada racional tenga una sola cortadura. $\blacksquare$")
        ar,ab=doble(); p[1:].set_opacity(0); p[0].set_opacity(1)
        s.play(FadeIn(ar,ab,p[0]),FadeOut(C0),FadeIn(C),run_time=.6); s.add(p)
        s.en("s15",0,1.6); s.play(ar.animate.set_opacity(.22),run_time=.7)
        s.hasta(TM[("s15",0)]['t1']-.35); s.play(FadeOut(ar,ab),FadeIn(K,ao,lr,eq),p[1:].animate.set_opacity(.15),run_time=.7)
        s.en("s15",1); s.leer(p,1,ao.animate.scale(1.5),rt=.4); s.play(ao.animate.scale(1/1.5),run_time=.5); s.en('s15',1,1.7); s.play(Create(marca(C,0)),run_time=.5)
        s.en("s15",2); x=R.pto(2.5,"r+1",TI); s.leer(p,2); s.en("s15",2,2.6); s.play(FadeIn(x),Create(marca(C,1)),run_time=.6)
        s.en("s15",3); P=R.pto(.9,"p",CP);Q=R.pto(.1,"q",CQ); s.leer(p,3,FadeOut(x)); s.en("s15",3,1.7); s.play(FadeIn(Q,P),run_time=.5)
        s.en("s15",3,4.6); s.play(Create(marca(C,2)),run_time=.6)
        s.en("s15",4,-.1); mx=tx("máximo",c=CM,fs=36).next_to(lr,DOWN,buff=.15); s.leer(p,4,FadeOut(P,Q)); s.en('s15',4,1.7); s.play(FadeIn(mx),ao.animate.set_color(CM),Create(marca(C,3,False)),run_time=.7)
        s.en("s15",5); s.leer(p,5)
        s.en("s16",0,-.6); rest=[m for m in s.mobjects if m not in (s.cab,s.va,s.mo)]; s.cap(10,*[FadeOut(m) for m in rest])
        kw=dict(H=.9,B0=32); A=Regla(y=.1,corte=1.5,**kw);B=Regla(y=-2.65,corte=1.5,cerrado=True,**kw)
        ka,kb=A.marcas(),B.marcas(); aa,ab=A.aro(1.5),B.aro(1.5,True); la,lb=rot(A,1.5,"r",PAPEL),rot(B,1.5,"r",PAPEL)
        ea=mt(SETR,c=AZ,fs=40).move_to([-3.6,1.42,0]); eb=mt(SL,c=AZ,fs=40).move_to([-3.6,-1.33,0])
        s.play(FadeIn(ka,kb,la,lb,ea,eb),FadeIn(aa,ab),run_time=.7); s.play(aa.animate.scale(1.6),ab.animate.scale(1.6),run_time=.6); s.play(aa.animate.scale(1/1.6),ab.animate.scale(1/1.6),run_time=.6)
        s.en("s16",1); s.play(VGroup(ka,la,ea,aa).animate.set_opacity(.25),run_time=.5); aa.set_fill(FONDO,1)
        u=tx("último elemento",c=CM,fs=34).next_to(lb,DOWN,buff=.12); s.en("s16",1,1.6); s.play(FadeIn(u),ab.animate.set_color(CM),run_time=.6)
        s.en("s16",1,5.2); m=mt(r"\frac{r+r}2=r",c=CM,fs=50).move_to([4.3,-1.2,0]); s.play(FadeIn(m),run_time=.6)
        s.en("s16",2,-.1); s.play(VGroup(ka,la,ea).animate.set_opacity(1),aa.animate.set_stroke(PAPEL,opacity=1),FadeOut(u,m),VGroup(kb,lb,eb,ab).animate.set_opacity(.25),run_time=.5)
        ok=tx("es una cortadura",c=CQ,fs=40).move_to([3.7,1.42,0]); s.en("s16",2,1.6); s.play(FadeIn(ok),run_time=.6)
        s.en("s16",3,-.3); s.play(FadeOut(kb,lb,eb,ab,ok),run_time=.5)
        f=mt(r"\mathbb Q\ni\ r\ \longmapsto\ r^{\ast}\ \in\mathbb R",fs=64).move_to([0,-2.0,0]); s.play(FadeIn(f),run_time=.8)
        s.en("s16",4,-.2); s.play(FadeOut(f,ka,aa,la,ea),run_time=.5)
        c=2**.5; D=Regla(corte=c); kd=D.marcas(); es=mt(r"\sigma=\{q\in\mathbb Q: q<0\ \text{o}\ q^2<2\}",c=AZ,fs=52).move_to([0,1.1,0])
        s.play(FadeIn(kd),run_time=.7); s.en("s16",4,4.2); h=DashedLine(D.p(c,-.15),D.p(c,D.H+.25),color=ORO,stroke_width=4); lh=tx("¿algún racional produce este corte?",c=ORO,fs=34).next_to(D.p(c,-.15),DOWN,buff=.15)
        s.play(Create(h),FadeIn(lh),run_time=.8); s.en("s16",4,6.6); s.play(FadeIn(es),run_time=.8)
        s.hasta(TM[("s16",4)]['t1']+.7)
        s.fin_=True
        t=Text("Análisis in extenso",font="Lora",font_size=46,color=PAPEL,weight=MEDIUM); L=emblema(1.15)
        g=Group(L,t,nota("VOLUMEN I   ·   A. PEÑA",22,ORO),nota("Narración con la voz sintética de Matemática Abierta. Animación en Manim.",18),nota("Música de apertura: «Simple Piano Logo», de _MC5_ (CC BY 4.0), adaptada.",18)).arrange(DOWN,buff=.36)
        s.play(*[FadeOut(m) for m in s.mobjects],run_time=.6); s.play(FadeIn(g),run_time=.8); s.hasta(s.final-.7); s.play(FadeOut(g),run_time=.62)
