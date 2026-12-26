import film5 as f
from film5 import W,H,FPS,S,E,pixsurf
import numpy as np,cairo,sys,subprocess as sp,os,time
buf=np.zeros((H,W,4),np.uint8);surf=pixsurf(buf);f.ctx=cairo.Context(surf)
f.ctx.set_line_join(cairo.LINE_JOIN_ROUND);f.ctx.set_line_cap(cairo.LINE_CAP_ROUND)
def paint(t):
 f.t=t
 if t<430.28:f.ball()
 elif t<454.12:f.attrib()
 elif t<462.88:f.returning()
 elif t<500.58:f.versions()
 elif t<524.25:f.collage()
 else:f.legend()
 surf.flush()
def mont():
 cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-video_size','1920x1080','-framerate','24','-i','pipe:0','-vf',f"scale=544:306,tile={sys.argv[1]}:padding=1",'-frames:v','1','-q:v','2','preview.jpg']
 p=sp.Popen(cmd,stdin=sp.PIPE)
 for arg in sys.argv[2:]:
  paint(float(arg));p.stdin.write(buf.data)
 p.stdin.close();assert not p.wait()
def encode(s,e,fn):
 cp=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-video_size','1920x1080','-framerate','24','-i','pipe:0','-c:v','libx264','-crf','17','-g','48','-an','-threads','2','-filter_threads','1','-pix_fmt','yuv420p','-preset','veryfast','-r','24',fn]
 p=sp.Popen(cp,stdin=sp.PIPE)
 t0=time.monotonic()
 for i in range(s,e):
  paint(i/24);p.stdin.write(buf.data)
  if i%240==0:print(i,e,round(time.monotonic()-t0,2),flush=True)
 p.stdin.close();assert not p.wait()
# Las dos variantes de producción solo difieren en el directorio de imágenes y la salida.
if sys.argv[1]=='render':encode(S,E,'../chapters/05.mp4')
elif sys.argv[1]=='umbral':
 f.A=f.Path('../../umbral/poliedro/assets')
 encode(S,E,'../../umbral/poliedro/cap05.mp4')
elif sys.argv[1]=='dodecaedro':
 # Primer corte de paint, antes de la entrada de los facsímiles.
 encode(S,f.math.ceil(430.28*FPS),'../chapters/05-dodecaedro.mp4')
else:mont()
