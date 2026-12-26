"""Jamblichus §247. Cue clock = time on mastered Spanish narration.
Uses Manim's CE Cairo camera to typeset the moving vector layer.
Projection of all 20 vertices of the Manim dodecahedron is orthographic.
Ejecutar desde film/poliedro con el entorno indicado en README.md.
"""
from manim import *
from pathlib import Path
from functools import lru_cache
from scipy.spatial.transform import Rotation
import cairo,math,sys,subprocess,json,os,time
import numpy as np
W,H,FPS=1920,1080,24
S,E=9831,12975
P='#F7F2E7';INK='#163F41';BR='#A55B26';OL='#586845';SEA='#146E6A'
N='#0D2832';ICE='#96D8D1';GOLD='#F4BA5C';FOOT='#BED2CF'
A=Path('../assets');out=Path('../chapters')
config.pixel_width=W;config.pixel_height=H;config.frame_rate=24
config.media_dir='media'
cam=Camera(pixel_width=W,pixel_height=H,frame_rate=24,background_color=BLACK,background_opacity=0)
config.disable_caching=False
scale=W/cam.frame_width
@lru_cache(None)
def rgb(hexcode):
 return tuple(int(hexcode[i:i+2],16)/255 for i in (5,3,1))
def source(col,opacity=1):ctx.set_source_rgba(*rgb(col),opacity)
def ramp(t,start,end):
 a=min(1,max(0,(t-start)/(end-start)))
 return a*a*(3-2*a)
def at(start,dur=.5):return ramp(t,start,start+dur)
def span(a,b,in_t=.49,out_t=.4):return at(a,in_t)*(1-at(b-out_t,out_t))
def lerp(a,b,k):return a+k*(b-a)
def intro(f,width=24):return (1-f)*width
def color(c):return '#%02x%02x%02x'%tuple(round(max(0,min(1,float(v)))*255) for v in c)
def mix(c,d,f):return color([(1-f)*a+f*b for a,b in zip(rgb(c)[::-1],rgb(d)[::-1])])
def bg(cc,a=1.):
 if a>0:source(cc,a);ctx.paint()
def stroke(points,c,w=2,a=1.,closed=False,dash=None):
 if a<=0 or len(points)<2:return
 ctx.new_path();ctx.move_to(*points[0])
 for p in points[1:]:ctx.line_to(*p)
 if closed:ctx.close_path()
 source(c,a);ctx.set_line_width(w)
 if dash:ctx.set_dash(dash)
 ctx.stroke()
 if dash:ctx.set_dash([])
def fill(points,c,a=1.):
 if a<=0:return
 ctx.new_path();ctx.move_to(*points[0])
 for p in points[1:]:ctx.line_to(*p)
 ctx.close_path();source(c,a);ctx.fill()
def rule(x,y,xe,c,w=2,a=1,p=1):
 if p>0:stroke([(x,y),(lerp(x,xe,p),y)],c,w,a)
def circle(x,y,r,c,a=1,l=0,dash=None):
 if r<.1 or a<=0:return
 ctx.new_path();ctx.arc(x,y,r,0,2*PI)
 source(c,a)
 if dash:ctx.set_dash(dash)
 if l:ctx.set_line_width(l);ctx.stroke()
 else:ctx.fill()
 if dash:ctx.set_dash([])
def pixsurf(x):
 return cairo.ImageSurface.create_for_data(x,cairo.FORMAT_ARGB32,x.shape[1],x.shape[0])
@lru_cache(None)
def sprite(s,size,c=INK,kind='',limit=1730):
 font='Lato' if 's' in kind else 'Lora'
 txt=Text(s,font=font,weight=BOLD if 'b' in kind else NORMAL,slant=ITALIC if 'i' in kind else NORMAL,font_size=size/2.22,color=c,disable_ligatures=False)
 if txt.width*scale>limit:
  if txt.width*scale>1.15*limit:print("rescale",s,round(txt.width*scale),limit,flush=True)
  txt.scale_to_fit_width(limit/scale)
 cam.reset();cam.capture_mobjects([txt])
 w=int(txt.width*scale/2)+5;h=int(txt.height*scale/2)+5
 frag=cam.pixel_array[H//2-h:H//2+h,W//2-w:W//2+w].copy()
 return pixsurf(frag)
def stamp(z,x,y,a=1,align='c',k=1):
 if a<.002 or k<.001:return
 w=z.get_width();h=z.get_height();ctx.save()
 dx=0 if align=='l' else w if align=='r' else w/2
 ctx.translate(x,y);ctx.scale(k,k)
 ctx.set_source_surface(z,-dx,-h/2)
 ctx.paint_with_alpha(a)
 ctx.restore()
def text(s,x,y,size,c=INK,kind='',a=1,align='c',limit=1730,k=1):
 if a>.001:stamp(sprite(s,size,c,kind,limit),x,y,a,align,k)
@lru_cache(None)
def picture(key):
 m=ImageMobject(str(A/key));d=m.get_pixel_array().copy()
 return pixsurf(d)
def fac(key,x,y,width,a=1):
 if a<=0:return
 z=picture(key)
 stamp(z,x,y,a,k=width/z.get_width())
def line_heading(left,right,fi=1):
 text(left,125,104,34,SEA,'sb',fi,'l')
 text(right,1795,104,32,OL,'s',fi,'r')
 rule(126,158,1794,INK,1.5,.36*fi,fi)
def footer(s,fi=1):
 rule(128,936,1792,INK,1.5,.23*fi,fi)
 text(s,125,985,31,OL,'s',fi,'l')
def diamond(x,y,r,c,a=1):fill([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],c,a)
def bracket(x,y,xe,ye,c,o):
 if o<=0:return
 fill([(x,y),(xe,y),(xe,ye),(x,ye)],c,.12*o)
 rule(x,ye,xe,c,4,o,o)
def card(key,x,y,width,a=1):
 z=picture(key);h=z.get_height()*width/z.get_width()
 ctx.rectangle(x-width*.5+3,y-h*.5+7,width,h);source(INK,.09*a);ctx.fill()
 fac(key,x,y,width,a)
def gradstop(g,u,col,a):g.add_color_stop_rgba(u,*rgb(col),a)
def arob(c,x,y,r,a):
 g=cairo.RadialGradient(x,y,0,x,y,r);gradstop(g,0,c,a);gradstop(g,1,c,0)
 ctx.set_source(g);ctx.paint()
# derive vertices, faces and adjacency from Manim's platonic solid
body=Dodecahedron()
V=np.array(body.vertex_coords);V/=np.linalg.norm(V[0])
FF=np.array(body.faces_list);Nf=V[FF].mean(axis=1);Nf/=np.linalg.norm(Nf,axis=1,keepdims=True)
assert np.allclose(np.linalg.norm(V,axis=1),1)
tri=np.where(np.any(FF==8,axis=1))[0];assert len(tri)==3
def dodeca(x,y,r,M,alpha=1,sphere=0,mark=0,one=0,three=0,light=False):
 if alpha<.001:return
 ctx.save();ctx.push_group()
 ctx.translate(x,y);ctx.scale(r/345,r/345);r=345
 if sphere:
  g=cairo.RadialGradient(-120,-160,20,0,0,r)
  gradstop(g,0,ICE,.22*sphere);gradstop(g,.82,ICE,.05*sphere);gradstop(g,1,'#67CBD3',.19*sphere)
  ctx.new_path();ctx.arc(0,0,r,0,TAU);ctx.set_source(g);ctx.fill()
  circle(0,0,r,ICE,sphere*.88,2.8)
  for sx,sy,ang in [(r,100,-.16),(118,r,-.16),(304,r,-.16)]:
   ctx.save();ctx.rotate(ang)
   a=np.linspace(PI,2*PI,85);curve=np.c_[np.cos(a)*sx,np.sin(a)*sy]
   stroke(curve,ICE,1.45,sphere*.55,dash=[5,8]);stroke(-curve,ICE,1.55,sphere*.25,dash=[5,8]);ctx.restore()
 p=V@M.T;d=p[:,:2]*r;no=Nf@M.T
 order=np.argsort(no[:,2])
 for i in order:
  face=d[FF[i]];facing=no[i,2]
  if facing<=0:
   stroke(face,INK if light else ICE,1.4,.35,True,dash=[5,5]);continue
  lit=float(np.dot(no[i],[-.43,-.71,.56]))
  cc=mix('#27605E' if light else '#17494D','#8CD5BA' if light else '#7AC6B2',max(0,min(1,lit*.81+.22)))
  if i==5:cc=mix(cc,'#E9B25D',one)
  if i in tri:cc=mix(cc,['#A56623','#D29842','#EDCA80'][list(tri).index(i)],three)
  fill(face,cc,.9-.24*sphere+.14*three)
  stroke(face,'#144341' if light else '#B6DFCF',2.2,.96,True)
 if sphere:
  a=np.linspace(0,PI,78);ctx.save();ctx.rotate(-.16)
  for sx,sy in [(r,100),(118,r),(304,r)]:
   points=np.c_[np.cos(a)*sx,np.sin(a)*sy]
   stroke(points,ICE,1.65,sphere*.52)
  ctx.restore()
 # projected markers, preserving depth and the incidence of 3 faces at vertex 8 
 for i in np.argsort(p[:,2]):
  q=d[i]
  fvis=any(no[j,2]>.001 for j in np.where(np.any(FF==i,axis=1))[0])
  op=min(1,max(0,mark*1.4-i*.021))
  if i in FF[5]:op=max(op,one)
  if op:
   a=(.96 if fvis else .46)*op
   if fvis:
    circle(*q,9*op,N if not light else P,a*.94)
   circle(*q,(6.2 if fvis else 4)*op,GOLD if not light else BR,a,0 if fvis else 1.8)
  if i==8 and three:
   circle(*q,13,N,three*.96);circle(*q,9,P,three)
   circle(*q,23+3*math.sin(5*t),P,three*.86,2.7)
 ctx.pop_group_to_source();ctx.paint_with_alpha(alpha);ctx.restore()
def orientation(a,b,c):return Rotation.from_euler('xyz',[a,b,c],degrees=True).as_matrix()
def ball():
 bg(N);arob('#1F5353',595,425,905,.65)
 rise=at(409.64,.73);sw=span(410.4,428.3,2.3,1.4);marks=at(413.05,2.06)
 turn=at(419.45,4.5)
 R=orientation(22+7*math.sin(.48*(t-411))*(1-turn),lerp(-49+5.4*(t-409.64),-4,turn),lerp(-20,-8,turn))
 dodeca(545,555,359,R,rise,sw,marks,span(418.47,423,1,.8),span(423.25,427.8,1.05,.8))
 rule(1010,238,1743,ICE,2,.52*rise,rise)
 text('DODECAEDRO REGULAR',1005,180,37,ICE,'sb',rise,'l')
 a=span(410.28,416.4,.8,.44)
 text('La esfera',1004,412+intro(a),95,P,'',a,'l')
 text('circunscrita',1004,542+intro(a),95,GOLD,'i',a,'l')
 text('Los vértices tocan su superficie.',1005,722,43,FOOT,'s',span(413.4,416.42,.9,.41),'l')
 a=span(416.34,418.56,.43,.29)
 text('¿Cuántos',1004,420+intro(a),93,P,'',a,'l')
 text('vértices?',1004,547+intro(a),101,GOLD,'i',a,'l')
 a=at(418.5,.48);b=at(419.53,.5);c=at(421.51,.51);d=at(423.38,.67);e=at(426.04,.61)
 text('12 caras',1005,327,49,P,'',a,'l')
 text('5 esquinas por cara',1005,405,48,P,'',b,'l')
 text('12',1010,548,81,ICE,'',a,'l')
 text('× 5',1142,548,81,ICE,'',b,'l')
 text('=',1290,548,81,ICE,'',c,'l');text('60',1442,548,85,GOLD,'',c)
 text('3 caras por vértice',1006,684,46,P,'',d,'l')
 text('60 ÷ 3',1005,814,81,ICE,'',d,'l')
 text('=',1290,814,81,ICE,'',e,'l')
 text('20',1442,814,95,GOLD,'b',e,'c',k=1+.08*math.sin(PI*at(428.3,.9)))
 rule(1388,880,1501,GOLD,3,at(428.28),at(428.28,.65))
 text('vértices',1520,822,52,P,'i',e,'l')
 bg(N,1-rise);bg(P,at(429.62,.66))
def attrib():
 bg(P)
 a=at(430.24,.64);z=1-at(453.58,.54)
 line_heading('JÁMBLICO     /     VIDA PITAGÓRICA     /     § 88','Florencia     ·     Plut. 86.3     ·     f. 17v',a*z)
 # Preserve the complete line of manuscript 17v, already shown before this passage.
 zoom=at(430.4,15.5)
 card('img04.jpeg',960,370,1494+57*zoom,a*z)
 f=span(430.63,438.05,.62,.42)
 text('Hipaso',960,645+intro(f),93,INK,'',f)
 b=span(432.46,438.05,.6,.42)
 text('se hizo famoso',960,749,50,OL,'s',b)
 g=span(434.13,438.05,.57,.42)
 text('«como si hubiera descubierto»',960,846+intro(g),73,BR,'i',g)
 h=span(438.04,446.38,.62,.58)
 text('¿De quién habría sido el hallazgo?',960,656+intro(h),68,INK,'',h)
 v=span(440.8,446.38,.59,.57);e=at(442.7,1.04)
 text('«Aquel hombre»',960-e*327,822,69,OL,'i',v)
 rule(927,822,1080,BR,2.6,v,e)
 diamond(927+153*e,822,9,BR,v*e)
 text('Pitágoras',1340,819,80,BR,'',span(443.34,446.38,.63,.55))
 end=span(446.41,454.08,.62,.55)
 text('La atribución queda abierta.',960,667,70,INK,'',end)
 z1=span(448.72,454.08,.72,.52)
 text('«como si hubiera descubierto»',960,817+intro(z1),75,BR,'i',z1)
 # underline only "como si"
 rule(538,882,724,BR,3,z1,at(450.43,.9))
 footer('Biblioteca Medicea Laurenziana     ·     Copia medieval',a*z)
def returning():
 bg(P)
 a=at(454.08,.54);z=1-at(462.42,.46)
 line_heading('JÁMBLICO     /     VIDA PITAGÓRICA','§§ 246–247     ·     Edición de Deubner     ·     p. 132',a*z)
 b=at(456.61,2.02)
 w=1420+230*b
 x=960+35*b;y=477-28*b
 l=x-w/2;u=y-w/1203*187
 def pt(i,j):return l+w*i/1203,u+w*j/1203
 card('img01.jpeg',x,y,w,a*z)
 o=span(454.82,457.28,.75,.54)
 bracket(*pt(251,214),*pt(379,267),BR,o)
 text('§ 246    ·    Una tumba',960,835+intro(o),65,INK,'',o)
 c=at(457.23,1.2)*z
 bracket(*pt(12,321),*pt(74,366),BR,c)
 bracket(*pt(218,321),*pt(431,366),BR,at(458.75,.96)*z)
 text('§ 247',960,833+intro(c),80,BR,'',c)
 footer('Edición griega     ·     SLUB Dresden',a*z)
def lect(a):
 line_heading('JÁMBLICO     /     VIDA PITAGÓRICA     /     § 247','Dos versiones del castigo',a)
def versions():
 bg(P)
 a=at(462.84,.56)
 z=1-at(500.14,.44)
 x=at(486.41,1.23)
 # Position blurb moves up to make room for the second account, retaining its place in the bifurcation.
 titlex=143
 titley=321-62*x
 l0=469-94*x
 l1=584-132*x
 l2=699-160*x
 lect(a*z)
 rule(130,842,1790,INK,1.5,span(463,486.21)*.21)
 text('Según unos',titlex,titley+intro(a),78,BR,'i',a*z,'l')
 text('La divinidad se indigna.',titlex,l0,58-0,INK,'',at(464,.8)*z,'l',k=1-.24*x)
 g=at(468.98,.7)*z
 text('Un divulgador revela',titlex,l1,56,INK,'',g,'l',k=1-.21*x)
 h=at(470.8,.74)*z
 text('una figura de veinte ángulos.',titlex,l2,56,INK,'',h,'l',k=1-.21*x)
 u=span(463.22,474,.7,.54)
 text('§ 247',1410,494,207,'#D0CBAD','i',u)
 # entry from the papyrus to the account
 c=span(473.18,486.53,.64,.52)
 text('El divulgador perece en el mar.',143,927,51,SEA,'i',c,'l')
 p=span(475.9,486.79,.69,.68)
 R=orientation(21+3*math.sin((t-475.5)*.96),(t-476)*15-27,-17)
 if p>.001:dodeca(1410,461,226,R,p,0,1,at(479.45,.89),0,True)
 text('20 vértices',1410,770,55,BR,'',span(476.5,479.53,.5,.35))
 text('Dodecaedro',1410,770,59,SEA,'',span(479.57,486.53,.5,.42))
 text('¿Hipaso?',1410,926,58,BR,'i',span(482.79,486.53,.67,.51))
 rule(143,622,1771,INK,2,.26*z,at(487.11,1.16))
 q=at(489.07,.57)
 text('«Otros, en cambio…»',143,739+intro(q),71,SEA,'i',q*z,'l')
 g=at(492,.86)
 text('Otro divulgador da a conocer',143,848,45,INK,'',g*z,'l')
 text('lo irracional y lo inconmensurable.',143,924,45,INK,'',at(495.75,.92)*z,'l')
 # two readings share the same fate
 dy=772-368*x
 y=at(487.42,.82)
 yy=at(492.34,.8)
 if y>.001:
  rule(940,401,1185,BR,2,y*z,y)
  diamond(1187,401,7,BR,y*z)
  text('Perece en el mar.',1248,401,53,BR,'i',y*z,'l')
 if yy>.001:
  rule(940,813,1185,SEA,2,yy*z,yy)
  diamond(1187,813,7,SEA,yy*z)
  text('La misma suerte.',1248,813,53,SEA,'i',yy*z,'l')
def collage():
 bg(P)
 intro_a=at(500.55,.71)
 z=1-at(523.91,.64)
 switch=at(512.95,1.14)
 line_heading('JÁMBLICO     /     §§ 88 Y 247','Cómo se arma la leyenda',intro_a*z)
 # Passage numbers stay put, while the borrowed name travels between testimonies.
 y0=293;y1=556;y2=820-490*switch
 outtop=(1-at(512.53,.64))
 a=at(500.7,.61)*outtop
 b=at(501.41,.55)*outtop
 c=at(502.06,.63)*z
 text('§ 88',134,y0,59,OL,'',a,'l')
 text('Doce pentágonos',510,y0,60,INK,'',a,'l')
 text('§ 247',134,y1-31,55,OL,'',b,'l')
 text('Según unos',134,y1+42,38,BR,'i',b,'l')
 text('Veinte ángulos',510,y1,60,INK,'',b,'l')
 text('§ 247',134,y2-31,55,OL,'',c,'l')
 text('Según otros',134,y2+42,38,SEA,'i',c,'l')
 text('Inconmensurabilidad',510,y2,59,INK,'',c,'l')
 rule(135,423,1782,INK,1.8,b*.25)
 rule(135,684-222*switch,1782,INK,1.8,c*.25*(1-at(512.52,.22)+at(513.66,.42)))
 text('Hipaso',1484,y0,79,INK,'',a)
 first=at(505.49,2.54);second=at(509.59,2.03)
 indicator=at(504.88,.53)
 if indicator>.001:
  # Keep the first label behind while a semi-transparent copy drifts.
  crossed=first*(1-second)
  yy=lerp(lerp(y0,y1,first),y2,second)
  drift=47*(math.sin(PI*first)+math.sin(PI*second))
  text('Hipaso',1484+drift,yy,79,BR,'',.73*indicator*z)
  if first>.8 and second>.05:
   text('Hipaso',1484,y1,79,BR,'',.34*second*outtop)
  op=at(507.45,.67)
  text('INFERENCIA',1484+drift,yy+84,31,BR,'sb',op*z)
  rule(1359,yy+53,1609,BR,2,.75*op*z,op)
  stroke([[1280,303],[1280,max(303,yy)]],BR,2,.5*indicator*outtop,dash=[5,9])
  diamond(1280,max(303,yy),7,BR,indicator*outtop)
 # A new hypothesis (square) and an extra linguistic substitution (the finder).
 w=at(514.3,1.14)
 xx,yy,d=135,548,294
 if w:
  pts=[(xx+d,yy+d),(xx,yy+d),(xx,yy),(xx+d,yy),(xx+d,yy+d)]
  for j,(p,q) in enumerate(zip(pts,pts[1:])):
   v=max(0,min(1,w*4-j))
   if v>0:stroke([p,(lerp(p[0],q[0],v),lerp(p[1],q[1],v))],OL,4,z)
  g=at(516.23,.64)
  rule(xx,yy+d,xx+d,SEA,9,z,g)
  h=at(517.41,.77)
  if h:stroke([(xx,yy+d),(xx+d*h,yy+d-d*h)],BR,7,z)
  text('lado',xx+d/2,yy+d+62,44,SEA,'i',g*z)
  text('diagonal',xx+d+39,yy+66,43,BR,'i',h*z,'l')
 h=at(519.55,.74)
 text('dio a conocer',985,627,66,INK,'',h*z)
 f=at(521.43,.72)
 rule(752,633,1213,BR,5,.79*z,f)
 e=at(522.06,.62)
 text('descubrió',985,777,74,BR,'i',e*z)
 text('INFERENCIA',984,869,32,BR,'sb',e*z)
def legend():
 bg(P)
 # The painting fully covers the page just once. Pull it off the screen from the side of the hands first.
 a=at(524.23,.61);peel=at(529.08,1.47)
 if a*(1-peel)>.001:
  ctx.save()
  w=1920*(1-peel)
  ctx.rectangle(0,0,w,1080);ctx.clip()
  fac('sal.png',960,540,1925,a)
  if peel>.001:
   g=cairo.LinearGradient(w-67,0,w,0)
   gradstop(g,0,INK,0);gradstop(g,.88,INK,.28);gradstop(g,1,INK,.5)
   ctx.set_source(g);ctx.paint()
  b=span(524.7,529.42,.57,.4)
  text('LA LEYENDA',135,303,36,BR,'sb',b,'l')
  rule(136,354,382,BR,2,b,b)
  text('¿Y el',130,457,105,INK,'',span(525.6,529.31,.6,.41),'l')
  text('empujón?',125,601,115,INK,'i',span(527.01,529.26,.53,.42),'l')
  ctx.restore()
 f=at(530.16,.79)
 end=1-at(540.09,.55)
 line_heading('JÁMBLICO     /     VIDA PITAGÓRICA     /     § 247','Lo que dice la fuente',f*end)
 text('El divulgador queda sin nombre.',960,315,65,INK,'',f*end)
 # The relevant words on the opening line of §247.
 g=at(532.55,.81)*end
 card('img01.jpeg',960,585,1265,g)
 def srcpt(x,y):return 960+(x-601.5)*1265/1203,585+(y-187)*1265/1203
 bracket(*srcpt(510,320),*srcpt(950,366),BR,at(533.51,.88)*end)
 text('Se indignó la divinidad.',960,903,67,BR,'i',at(533.37,.83)*end)
