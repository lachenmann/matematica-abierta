"""Manim Community + Cairo. Reloj de montaje en segundos del máster de voz."""
import os, sys, time, math, json, subprocess, itertools
from pathlib import Path
import numpy as np
from functools import lru_cache
from manim import *
import cairo
from PIL import Image
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from matplotlib import rcParams
from matplotlib.path import Path as MPath
rcParams['mathtext.fontset']='stix'
FPS=24
W,H=1920,1080
config.pixel_width=W
config.pixel_height=H
config.frame_width=128/9
config.frame_height=8
config.frame_rate=FPS
PAPER='#F7F2E7'
INK='#163F41'
OCHRE='#AF672D'
OLIVE='#737B60'
TEAL='#1C8581'
FAINT='#CFD1BE'
BLUE='#196B6C'
WEAK='#A6B1A6'
SAND='#EBD9B9'
SEA='#CDE1D7'
GRAY='#53685D'
CLAY='#AA4F37'
def V(x,y):return np.array([x,y,0.])
def v2(a):return V(*a) if len(a)==2 else np.array(a)
def put(m,x,y,limit=12.45,align='center'):
 if m.width>limit:m.scale_to_fit_width(limit)
 m.move_to(V(x,y))
 if align=='left':m.shift(RIGHT*m.width/2)
 if align=='right':m.shift(LEFT*m.width/2)
 return m

def word(s,x,y,size=30,c=INK,limit=12.45,align='center',font='Lora',weight='NORMAL',italic=False):
 m=Text(s,font=font,font_size=size,color=c,weight=weight,slant='ITALIC' if italic else 'NORMAL',disable_ligatures=False)
 return put(m,x,y,limit,align)
def small(s,x,y,size=19,c=BLUE,limit=12.45,align='center'):
 return word(s,x,y,size,c,limit,align,font='Inter',weight='BOLD')
@lru_cache(180)
def template(s):
 # Typeset the mathematical expressions as vector outlines for the Manim camera.
 m=VMobject(fill_opacity=1,stroke_width=0)
 path=TextPath((0,0),'$'+s+'$',prop=FontProperties(size=1),size=1,usetex=False)
 root=None
 for verts, code in path.iter_segments(curves=True,simplify=False):
  vs=[V(xx,yy) for xx,yy in np.array(verts).reshape(-1,2)]
  if code==MPath.MOVETO:
   root=vs[0];m.start_new_path(root)
  elif code==MPath.LINETO:m.add_line_to(vs[0])
  elif code==MPath.CURVE3:m.add_quadratic_bezier_curve_to(*vs)
  elif code==MPath.CURVE4:m.add_cubic_bezier_curve_to(*vs)
  elif code==MPath.CLOSEPOLY and root is not None:m.add_line_to(root)
 return m
def eq(s,x,y,size=.58,c=INK,limit=12.45,align='center'):
 return put(template(s).copy().scale(size).set_fill(c,opacity=1),x,y,limit,align)
def dot(a,r=.05,c=INK):
 return Dot(point=v2(a),radius=r,color=c)
def line(a,b,c=INK,w=3.6):
 return Line(v2(a),v2(b),color=c,stroke_width=w,cap_style=CapStyleType.ROUND)
def ticks(a,b,c=INK,n=1,d=.17,s=.5):
 a,b=v2(a),v2(b);vec=b-a;unit=vec/np.linalg.norm(vec);perp=np.array([-unit[1],unit[0],0]);center=a+vec*s
 g=VGroup()
 for q in range(n):
  pos=center+unit*((q-(n-1)/2)*.077)
  g.add(line(pos-.5*d*perp,pos+.5*d*perp,c,3.6))
 return g
def shape(Ps,c=TEAL,opacity=.12,stroke=None,w=3):
 return Polygon(*(v2(p) for p in Ps),fill_color=c,fill_opacity=opacity,stroke_color=stroke or c,stroke_width=w if stroke else 0)
def box(x,y,w,h,c,opacity=1,rc=.07):
 return RoundedRectangle(width=w,height=h,corner_radius=rc,fill_color=c,fill_opacity=opacity,stroke_width=0).move_to(V(x,y))
def angle(a,b,c,r=.42,col=OCHRE,w=3.3):
 a,b,c=map(v2,(a,b,c))
 start=np.arctan2(*(a-b)[1::-1]);end=np.arctan2(*(c-b)[1::-1]);ang=((end-start+PI)%TAU)-PI
 return Arc(radius=r,start_angle=start,angle=ang,arc_center=b,color=col,stroke_width=w,cap_style=CapStyleType.ROUND)
def anglelabel(a,b,c,s,r=.78,col=OCHRE,size=.34):
 a,b,c=map(v2,(a,b,c));bis=(a-b)/np.linalg.norm(a-b)+(c-b)/np.linalg.norm(c-b);z=b+r*bis/np.linalg.norm(bis)
 return eq(s,*z[:2],size,col)
def poly(Ps,c=INK,w=3.8):
 return Polygon(*(v2(p) for p in Ps),stroke_width=w,stroke_color=c,fill_opacity=0)
def ease(t):t=max(0,min(1,t));return t*t*(3-2*t)
def lerp(a,b,u):return a+(b-a)*u
def padding(m,w=.18,h=.12,c=SEA):
 return box(*m.get_center()[:2],m.width+w*2,m.height+h*2,c,.9)
def group(*args):return VGroup(*args)
def frame(s):return round(s*FPS)

class Cue:
 def __init__(self,start,end,m,kind='fade',duration=.48,out=.29,z=2):
  self.start,self.end=start,end
  self.m=m;self.d=duration;self.out=out;self.z=z;self.kind=kind;self.cache=None;self.anim=None
  self.dynamic=callable(m)
  if kind=='draw':
   self.anim=Create(m.copy(),rate_func=linear,lag_ratio=1.0)
   self.anim.begin()
  if kind=='grow':
   self.anim=GrowFromCenter(m.copy(),rate_func=linear)
   self.anim.begin()
 def state(self,t):
  if t<self.start or t>=self.end:return None
  a=ease((t-self.start)/self.d) if self.d else 1
  b=ease((self.end-t)/self.out) if self.out else 1
  return a,b
class Film:
 def __init__(self,num):
  self.num=num
  self.cues=[]
  self.sec=json.loads(Path('../../voz/edit/secciones.json').read_text())[num-1]
  self.start,self.end=self.sec['inicio'],self.sec['fin']
  self.camera=Camera(pixel_width=W,pixel_height=H,frame_width=128/9,frame_height=8,background_color=PAPER)
  self.scale=H/8
  self.previous=None;self.last=None
 def add(self,a,b,m,kind='fade',d=.48,out=.29,z=2):
  self.cues.append(Cue(a,b,m,kind,d,out,z));return m
 def stroke(self,a,b,m,d=.75,out=.29,z=3):return self.add(a,b,m,'draw',d,out,z)
 def dynamic(self,a,b,fn,d=0,out=.29,z=3):return self.add(a,b,fn,'fade',d,out,z)
 def title(self,a,b,s):
  self.add(a,b,word(s,-6.18,2.68,37,INK,11.95,'left'),d=.5,out=.32,z=9)
 def head(self):
  label='SEGUNDA DEMOSTRACIÓN' if self.num==10 else 'TERCERA DEMOSTRACIÓN'
  self.add(self.start,self.end,small(f'{self.num}   /   {label}',-6.18,3.30,19,TEAL,10,'left'),z=9)
  self.stroke(self.start,self.end,line((-6.18,2.15),(6.18,2.15),FAINT,1.3),d=.92,z=9)
 def picture(self,m):
  # Standard Manim Cairo camera for all strokes, symbols and transformed paths.
  # Crop the layer to its vector bounds, retaining subpixel antialiasing.
  margin=28
  x0=max(0,int((m.get_left()[0])*self.scale+W/2)-margin)
  x1=min(W,int((m.get_right()[0])*self.scale+W/2)+margin+1)
  y0=max(0,int((-m.get_top()[1])*self.scale+H/2)-margin)
  y1=min(H,int((-m.get_bottom()[1])*self.scale+H/2)+margin+1)
  if x1<=x0 or y1<=y0:return None
  sr=cairo.ImageSurface(cairo.FORMAT_ARGB32,x1-x0,y1-y0)
  cx=cairo.Context(sr)
  cx.set_matrix(cairo.Matrix(self.scale,0,0,-self.scale,W/2-x0,H/2-y0))
  for elem in m.family_members_with_points():
   self.camera.display_vectorized(elem,cx)
  sr.flush()
  return sr,x0,y0
 def render(self,t):
  active=[];key=[]
  for j,u in enumerate(self.cues):
   st=u.state(t)
   if st is None:
    if t>=u.end:u.cache=None
    continue
   active.append((u,*st))
   key.append((j,*st,t if u.dynamic else 0))
  if key==self.previous:return self.last
  self.previous=key
  sr=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
  cx=cairo.Context(sr)
  cx.set_source_rgb(0xE7/255,0xF2/255,0xF7/255);cx.paint()
  for u,a,b in active:
   dy=0
   if u.dynamic:
    data=self.picture(u.m(t));opacity=a*b
   elif u.anim and a<1:
    if a<=0:continue
    u.anim.interpolate(a);data=self.picture(u.anim.mobject);opacity=b
   else:
    if u.cache is None:u.cache=self.picture(u.m)
    data=u.cache;opacity=a*b
    if u.kind=='rise':dy=round((1-a)*14)
   if data is None:continue
   surf,x,y=data
   cx.set_source_surface(surf,x,y+dy)
   if opacity>=1:cx.paint()
   else:cx.paint_with_alpha(opacity)
  sr.flush();self.last=bytes(sr.get_data())
  return self.last
 def run(self):
  self.cues.sort(key=lambda u:u.z)
  print('Layers',len(self.cues),flush=True)
  if len(sys.argv)>2:
   Path('qa').mkdir(exist_ok=True)
   for tm in map(float,sys.argv[2:]):
    im=Image.frombytes('RGBA',(W,H),self.render(tm)).convert('RGB')
    im.resize((900,506),Image.Resampling.LANCZOS).save('qa/%g.jpg'%tm,quality=95)
   return
  a,b=frame(self.start),frame(self.end)
  cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-vf','format=yuv420p','-c:v','libx264','-threads','2','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-video_track_timescale','12288','-movflags','+faststart',f'{self.num}.def.mp4']
  enc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  t0=time.time()
  for f in range(a,b):
   enc.stdin.write(self.render(f/FPS))
   if (f-a)%240==0:print('frame',f-a,'of',b-a,'elapsed',round(time.time()-t0,2),flush=True)
  enc.stdin.close();assert enc.wait()==0
  Path(f'{self.num}.def.mp4').replace(f'../chapters/{self.num}.mp4')
  print('finished',self.num,b-a,round(time.time()-t0,2))
