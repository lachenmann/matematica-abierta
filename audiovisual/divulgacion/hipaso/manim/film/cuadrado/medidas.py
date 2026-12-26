from trazos import *
from math import sqrt

def shelf(c,t,headertext):
 h=header(c.i,headertext)
 c.at(t,.40,inup(h));return h

def ruleunit(x,y,unit=.67):
 return VGroup(tick(x-unit/2,y,unit,.24,OCH),M('u',x,y+.37,.55,OCH))
def ar(h,s):
 return tuple(out(v) for v in h if v not in s)
def make8(render):
 c=Reel(8,render);A=c.at
 # Una medida, mostrada primero sobre magnitudes que sí la admiten.
 h=shelf(c,769.79,'Una unidad para dos longitudes')
 x=-5.6;u=.96
 sample=span(x,1.22,u,OCH,.37,True);name=M('u',x+1.37,1.22,.61,OCH)
 A(770.25,.59,create(sample),add(name))
 for j,(n,y,t,col,var) in enumerate([(5,.02,771.20,INK,'a'),(8,-1.17,774.06,AQUA,'b')]):
  a=span(x,y,u*n,col,.37,faint=True)
  A(t,.30,create(a))
  for z in range(n):
   piece=span(x+z*u,y,u,col,.37);piece.set_fill(col,opacity=.26 if z%2==0 else .11)
   A(t+.34+z*(.341 if j==0 else .235),.33 if j==0 else .22,ghost(sample,piece,-.15))
  A(t+2.25,.40,inup(M(rf'{var} = {n}u',4.22,y,.69,col)))
 A(777.02,.52,create(rule(-5.59,5.45,-1.96)),inup(text('Una medida común',0,-2.74,32,OCH,it=True)))
 c.clear(778.67,.38)
 # El caso del cuadrado.
 h=shelf(c,779.15,'El lado y la diagonal')
 x,y,s=-5.62,-2.49,3.68;d=s*sqrt(2)
 sq=draw_square(x,y,s);dg=hyp(x,y,s)
 A(779.67,1.05,create(sq))
 A(780.8,.78,create(dg),inup(M('s',x+s/2,y-.38,.61)),inup(M('d',x+s*.42,y+s*.62,.58,AQUA)))
 dx=-.16;dy=.89;sy=-.06
 sd=span(dx,dy,d,AQUA,.18);ss=span(dx,sy,s,INK,.18)
 dl=M('d',dx-.52,dy,.56,AQUA);sl=M('s',dx-.52,sy,.56)
 hdiag=ghost(dg,sd)
 A(781.77,.66,hdiag,add(dl))
 c.drop(hdiag[1].mobject);c.add(sd)
 hside=ghost(Line(P(x,y),P(x+s,y),color=INK),ss)
 A(782.46,.66,hside,add(sl))
 c.drop(hside[1].mobject);c.add(ss)
 A(783.23,.6,inup(text('Inconmensurables',2.22,-1.40,31,INK,it=True)),inup(text('Ninguna medida común',2.22,-2.10,23,OCH)))
 A(785.45,.56,inup(text('¿Cómo buscarla?',2.22,-2.94,27,AQUA,it=True)))
 c.clear(786.89,.38,keep=(h,sd,ss,dl,sl))
 # Ampliación uniforme de ambos segmentos para poder ver el tercer resto.
 x=-4.96;d=9.40;s=d/sqrt(2);r=d-s;q=s-2*r;p=r-2*q
 Y=[1.26,.12,-1.02];H=.37
 A(787.31,.62,tx(sd,span(x,Y[0],d,AQUA,H,faint=True)),tx(ss,span(x,Y[1],s,INK,H,faint=True)),tx(dl,M('d',x-.56,Y[0],.59,AQUA)),tx(sl,M('s',x-.56,Y[1],.59)))
 A(788.08,1.56,ghost(ss,span(x,Y[0],s,INK,H)))
 rem1=span(x+s,Y[0],r,OCH,H)
 A(790.48,.61,create(rem1))
 f1=M('d = s + r_1',0,-2.66,.68)
 A(791.23,.72,inup(M('r_1',x+d+.62,Y[0],.62,OCH)),inup(f1))
 new=rem1.copy();c.add(new)
 A(793.41,1.36,tx(new,span(x,Y[1],r,OCH,H),.31))
 A(795.88,.55,glow(new,amp=1))
 A(797.32,.85,ghost(new,span(x+r,Y[1],r,OCH,H)))
 rem2=span(x+2*r,Y[1],q,AQUA,H)
 f2=M('s=2r_1+r_2',1.98,-2.66,.64)
 A(799.1,.73,create(rem2),inup(M('r_2',x+s+.62,Y[1],.62,AQUA)),shift(f1,-2.36,0),inup(f2))
 # Separar las identidades al agruparlas en una misma línea.
 
 A(801.14,.85,ghost(rem1,span(x,Y[2],r,OCH,H,False,True)),inup(M('r_1',x-.56,Y[2],.54,OCH)))
 A(802.30,1.07,ghost(rem2,span(x,Y[2],q,AQUA,H),.37))
 A(804.07,.89,ghost(rem2,span(x+q,Y[2],q,AQUA,H),.37))
 rem3=span(x+q*2,Y[2],p,PLUM,H,True)
 A(806.22,.65,create(rem3),inup(M('r_3',x+r+.62,Y[2],.62,PLUM)),shift(f1,-1.67,0),shift(f2,-1.98,0),inup(M('r_1=2r_2+r_3',4.1,-2.66,.64)))
 A(807.14,.65,glow(rem3,OCH,1.14))
 c.clear(808.43,.48)
 # Hipótesis de medida común. La regla no pretende representar una medida amparada por el dibujo.
 h=shelf(c,809.05,'La regla en el bolsillo')
 xr=-5.92;yr=-.47;w=4.50;step=w/6
 wood=Rectangle(width=w,height=.91,stroke_color=OCH,stroke_width=2.8,fill_color=OCH,fill_opacity=.12).move_to(P(xr+w/2,yr))
 marks=VGroup(*[vert(xr+j*step/4,yr+.45,yr+(.02 if j%4==0 else .25 if j%2==0 else .31),OCH,2.3 if not j%4 else 1.4) for j in range(1,24)])
 A(809.79,.92,create(wood))
 A(811.01,1.27,create(marks))
 z=ruleunit(xr+2.5*step,yr+.85,step)
 A(812.48,.67,create(z),inup(note('HIPÓTESIS',-3.66,1.47,18,OCH)))
 A(813.89,.56,create(vert(-.63,-2.87,1.62)))
 A(814.51,.56,inup(M('d = m u',1.36,1.20,.70,AQUA)))
 A(815.31,.59,inup(M('s = n u',4.37,1.2,.70,INK)))
 A(816.35,.64,inup(text('m y n enteros positivos',2.82,.39,22,OLIVE,it=True)))
 A(818.24,.82,inup(M('r_1=d-s',2.82,-.69,.75,OCH)))
 A(820.95,1.10,inup(M('r_1 = (m-n)u',2.82,-1.84,.79)))
 A(823.00,.80,create(rule(.44,5.19,-2.51,OCH,2.7)))
 A(825.57,.70,inup(M('r_2 = s - 2 r_1',-3.66,-1.83,.69,INK)))
 A(827.18,.76,inup(text('La unidad se conserva.',-3.66,-2.76,24,AQUA,it=True)))
 c.clear(829.94,.41)
 h=shelf(c,830.48,'Una objeción')
 x=-5.47;y=.60
 for n,t in enumerate([831.50,832.91,833.76]):
  X=x+2.52*n
  A(t,.53,inup(M('r_{%d}'%(n+1),X+.53,y,.80,OCH)),create(rule(X+1.30,X+2.30,y,GRID,2.1)))
 A(835.19,.54,inup(M(r'\ldots',2.99,y,.83,OLIVE)),create(rule(3.55,4.22,y,GRID,2.1)))
 A(836.49,.60,inup(M('r_{1000}',5.15,y,.75,AQUA)))
 A(837.47,.70,inup(text('¿Y si al final no sobra nada?',0,-1.55,34,INK,it=True)))
 c.clear(839.66,.49)
 # Algoritmo de Euclides con unidades centimétricas.
 h=shelf(c,840.31,'Dos tiras de papel')
 x=-5.31;u=.413;H=.29;Y=[1.39,.38,-.63,-1.64]
 sizes=[17,12,5,2];cols=[AQUA,INK,OCH,AQUA]
 def strip(n,x,y,co,faint=False):
  v=span(x,y,n*u,co,H,faint=faint)
  ticks=VGroup(*[vert(x+i*u,y-H/2,y+H/2,co,1.22) for i in range(1,n)])
  return VGroup(v,ticks) if n>1 else v
 bars=[];values=[]
 A(841.10,.53,inup(note('cm',x-.54,1.9,15,OLIVE)))
 for j,t in enumerate([841.91,843.09]):
  v=strip(sizes[j],x,Y[j],cols[j],True);bars.append(v)
  label=M(str(sizes[j]),x-.54,Y[j],.58,cols[j])
  A(t,.76,create(v),inup(label))
 for j,(t,t2,tr) in enumerate([(845.07,None,847.19),(848.94,849.85,851.62),(853.19,854.18,855.88)]):
  n,r,s0=sizes[j+1],(5,2,1)[j],sizes[j]
  col=cols[j+1];cr=(OCH,AQUA,PLUM)[j]
  A(t,1.24 if j==0 else .76,ghost(bars[j+1],strip(n,x,Y[j],col)))
  if t2:A(t2,.83,ghost(bars[j+1],strip(n,x+n*u,Y[j],col)))
  rx=x+(s0-r)*u
  leftover=strip(r,rx,Y[j],cr)
  eq=M(['17=12+5','12=2\\cdot 5+2','5=2\\cdot 2+1'][j],4.12,Y[j],.59,INK)
  A(tr,.46,create(leftover),inup(eq))
  if j<2:
   v=leftover.copy();c.add(v);bars.append(v)
   A(tr+.52,.74,tx(v,strip(r,x,Y[j+2],cr,True),.19),add(M(str(r),x-.54,Y[j+2],.58,cr)))
  else:unit=leftover
 A(857.50,.64,create(rule(-5.83,5.72,-2.25)))
 A(858.28,.56,inup(text('Restos',-4.92,-2.91,24,OLIVE,it=True)))
 for j,r in enumerate([5,2,1]):
  A(858.91+j*.48,.38,inup(M(str(r),-2.51+j*1.62,-2.91,.70,cols[(j+2)%4] if j!=2 else PLUM)))
  if j<2:A(859.29+j*.48,.10,create(rule(-2.10+j*1.62,-1.30+j*1.62,-2.91,GRID,2.0)))
 A(861.36,.61,glow(unit,OCH,1.14))
 A(863.40,.92,ghost(unit,strip(1,x,Y[3],PLUM),.4))
 A(865.00,.86,ghost(unit,strip(1,x+u,Y[3],PLUM),.4))
 A(866.08,.67,inup(M(r'2=2\cdot 1',4.12,Y[3],.60,INK)),create(rule(1.14,1.96,-2.91,GRID,2.0)))
 A(867.93,.44,inup(M('0',2.51,-2.91,.74,OCH)),inup(text('Exacto.',4.69,-2.91,26,OCH,it=True)))
 c.clear(869.10,.43)
 h=shelf(c,869.64,'Volvamos al cuadrado')
 x,y,s=-5.55,-2.52,3.89
 A(870.13,.91,create(draw_square(x,y,s)))
 A(871.09,.88,create(hyp(x,y,s)),add(M('s',x+s/2,y-.39,.58)))
 A(872.13,.57,add(M('d',x+s*.40,y+s*.59,.58,AQUA)),inup(text('¿Habrá un último resto?',2.09,-.56,29,INK,it=True)))
 c.done()
if __name__=='__main__':make8('run' in sys.argv)
