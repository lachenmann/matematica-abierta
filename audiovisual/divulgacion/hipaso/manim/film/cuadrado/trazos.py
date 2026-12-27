"""
Hipaso / Matemática Abierta — movimientos 8 y 9.
Manim Community: dibujo vectorial, interpolación y cámara Cairo.
Tiempos del máster, sin desplazar por la cabecera. La referencia es 24p.
"""
from __future__ import annotations
import sys, os, json, hashlib, re, math
from pathlib import Path
from fractions import Fraction
import numpy as np
from manim import *
from manim.camera.camera import Camera
from PIL import Image
import matplotlib
from matplotlib import mathtext
from matplotlib.font_manager import FontProperties
from time import monotonic
matplotlib.rcParams["mathtext.fontset"]="stix"
D=Path(__file__).resolve().parent
os.chdir(D)
for p in ['svg','mini','media/texts']:Path(p).mkdir(exist_ok=True,parents=True)
SECS=json.loads(Path('../../voz/edit/secciones.json').read_text())
PAPER='#F7F2E7'; INK='#163F41'; OCH='#AF672D'; OLIVE='#737B60'; AQUA='#1C8581'; GRID='#CFD1BE'
SEAGLASS='#C5E1D6'; PLUM='#934D37'
FPS=24
F_W=128/9
P=lambda x,y: np.array([x,y,0.])
CF=1
def lft(v,x,y):
 v.move_to(P(x+v.width*.5,y));return v
def title(s,x,y,size=37,col=INK):
 return lft(Text(s,font='Lora',font_size=size,color=col),x,y)
def text(s,x,y,size=27,col=INK,it=False,bold=False,sans=False):
 v=Text(s,font='Inter' if sans else 'Lora',font_size=size,color=col,slant='ITALIC' if it else 'NORMAL',weight='BOLD' if bold else 'NORMAL')
 v.move_to(P(x,y));return v
def note(s,x,y,size=19,col=AQUA,left=False):
 v=Text(s,font='Inter',font_size=size,color=col,weight='BOLD')
 return lft(v,x,y) if left else v.move_to(P(x,y))
def rule(x1,x2,y,c=GRID,w=1.3):
 return Line(P(x1,y),P(x2,y),color=c,stroke_width=w)
def vert(x,y1,y2,c=GRID,w=1.3):
 return Line(P(x,y1),P(x,y2),color=c,stroke_width=w)
def mathobj(s,x,y,h=.70,c=INK,left=False):
 seed=hashlib.md5(s.encode()).hexdigest()[:16]; path=Path(f'svg/{seed}.svg')
 if not path.exists():
  mathtext.math_to_image('$'+s+'$',str(path),prop=FontProperties(size=64),format="svg",color="#000000")
  v=re.sub('<g id="patch_1">.*?</g>','',path.read_text(),flags=re.DOTALL)
  path.write_text(v)
 raw=path.read_text(); ht=float(re.search(r'height="([0-9.]+)pt',raw).group(1))
 v=SVGMobject(str(path.absolute()),height=None).set_fill(c,1).set_stroke(width=0)
 v.set_height(h*ht/64)
 return lft(v,x,y) if left else v.move_to(P(x,y))
M=mathobj
def span(x,y,w,c=INK,h=.28,solid=False,faint=False):
 return Rectangle(width=w,height=h,fill_color=c,fill_opacity=1 if solid else (.09 if faint else .22),stroke_color=c,stroke_width=2.2 if faint else 3.1).move_to(P(x+w*.5,y))
def tick(x,y,w,h=.28,c=INK):
 return VGroup(rule(x,x+w,y,c,3.1),vert(x,y-h/2,y+h/2,c,3.1),vert(x+w,y-h/2,y+h/2,c,3.1))
def badge(sym,x,y,color=OCH):
 return VGroup(Circle(radius=.27,fill_opacity=.12,fill_color=color,stroke_color=color,stroke_width=1.3).move_to(P(x,y)),M(sym,x,y,.47,color))
def header(i,phrase):
 return VGroup(note('08   /   MAGNITUDES' if i==8 else '09   /   PRIMERA DEMOSTRACIÓN',-6.18,3.30,19,AQUA,left=True),title(phrase,-6.18,2.68),rule(-6.18,6.18,2.15))
def guide(x,y,w,c=GRID):
 return DashedLine(P(x,y),P(x+w,y),dash_length=.09,dashed_ratio=.52,color=c,stroke_width=2)
def draw_square(x,y,a,col=INK,st=4,f=0):
 return Square(side_length=a,stroke_color=col,stroke_width=st,fill_color=col,fill_opacity=f).move_to(P(x+a/2,y+a/2))
def hyp(x,y,a,col=AQUA,st=5):
 return Line(P(x,y),P(x+a,y+a),stroke_color=col,stroke_width=st)
def dot(x,y,c=OCH):
 return Dot(P(x,y),radius=.056,color=c)
def tri(p,q,r,c):
 return Polygon(p,q,r,stroke_width=3,stroke_color=c,fill_color=c,fill_opacity=.19)
def add(v):return ('new',FadeIn(v))
def inup(v):return ('new',FadeIn(v,shift=UP*.12))
def create(v):return ('new',Create(v))
def out(v):return ('out',FadeOut(v))
def tx(v,to,path_arc=0):return ('tx',Transform(v,to,path_arc=path_arc))
def glow(v,col=OCH,amp=1.05):return ('tx',Indicate(v,color=col,scale_factor=amp))
def shift(v,dx,dy):return tx(v,v.copy().shift(P(dx,dy)))
def ghost(v,to,path_arc=0):return ('new',Transform(v.copy(),to,path_arc=path_arc))
def rotate(v,angle,pt):return ('tx',Rotate(v,angle,about_point=pt))
def line_flash(v):return ('outnew',ShowPassingFlash(v,time_width=.6))
def dist(v,x,y):return v.copy().move_to(P(x,y))
def ramp(a):
 t=max(0.,min(1.,a))
 return t*t*(3.-2.*t)
class Reel:
 def __init__(self,i,render=False):
  self.i=i;self.render=render;self.started=monotonic();self.count=0;self.tzero=round(SECS[i-1]['inicio']*FPS);self.pos=self.tzero;self.last=round(SECS[i-1]['fin']*FPS);self.els=[]
  self.W,self.H=(1920,1080) if render else (848,477)
  config.frame_height=8;config.frame_width=F_W;config.pixel_height=self.H;config.pixel_width=self.W;config.frame_rate=FPS;config.background_color=PAPER
  self.cam=Camera(background_color=PAPER,frame_height=8,frame_width=F_W,pixel_height=self.H,pixel_width=self.W)
  if render:
   import av
   self.av=av;self.file=av.open(f'../chapters/{i:02d}.mp4','w')
   self.stream=self.file.add_stream('libx264',rate=FPS)
   self.stream.width=self.W;self.stream.height=self.H;self.stream.pix_fmt='yuv420p';self.stream.thread_count=2
   self.stream.options={'crf':'17','preset':'veryfast','tune':'animation','threads':'2','g':'96'}
  self.stale=True
 def add(self,*els):
  self.els.extend(els);self.stale=True
 def drop(self,*els):
  for v in els:
   if v in self.els:self.els.remove(v)
  self.stale=True
 def frame(self):
  self.cam.reset();self.cam.capture_mobjects(self.els)
  return self.cam.pixel_array
 def put(self,n=1):
  if self.render and n>0:
   if self.stale:
    self.vf=self.av.VideoFrame.from_ndarray(self.frame(),format='rgba').reformat(format='yuv420p')
    self.stale=False
   for i in range(n):
    self.vf.pts=self.pos-self.tzero+i
    for pkt in self.stream.encode(self.vf):self.file.mux(pkt)
  self.pos+=n
 def at(self,t,d,*items):
  start=round(t*FPS);end=round((t+d)*FPS)
  assert start>=self.pos-1,(self.pos/FPS,t,d)
  self.put(max(0,start-self.pos))
  for kind,anim in items:
   if kind in ('new','outnew'):self.add(anim.mobject)
   anim.begin()
  if self.render:
   nf=end-self.pos
   for j in range(nf):
    for kind,anim in items:anim.interpolate((j+1)/nf)
    self.stale=True;self.put()
  else:self.pos=end
  for kind,anim in items:
   anim.finish()
   if kind in ('out','outnew'):self.drop(anim.mobject)
  self.stale=True
  self.count+=1
  if not self.render:
   if self.els:
    Image.fromarray(self.frame()).convert('RGB').save(f'mini/{self.i:02d}-{self.count:03d}-{t:07.2f}.jpg',quality=91)
    for v in self.els:
     if v.get_right()[0]>6.33 or v.get_left()[0]<-6.33 or v.get_top()[1]>3.56 or v.get_bottom()[1]<-3.56:print('outside',t,v.get_center(),v.width,v.height)
  elif self.count%10==0:print(self.i,self.count,round(t,2),round(monotonic()-self.started,1),flush=True)
 def clear(self,t,d=.4,keep=()):
  self.at(t,d,*(out(v) for v in self.els if v not in keep))
 def done(self):
  assert self.last>=self.pos
  self.put(self.last-self.pos)
  if self.render:
   for pkt in self.stream.encode():self.file.mux(pkt)
   self.file.close()
  print('Listo',self.i,self.count,self.pos-self.tzero,round(monotonic()-self.started,1),flush=True)
