"""Monta la ampliación de Hipaso a partir de los medios de producción.

Ejecutar desde una carpeta de trabajo fuera del repositorio.
Las entradas se leen de medios/ y las salidas se escriben en salida/.
Los cortes son fotogramas [inicio, fin) del original, a 24 fps.
"""
from pathlib import Path
import sys,os,subprocess as sp,time,json,shutil,hashlib,contextlib,re,bisect,argparse
from fractions import Fraction
from collections import namedtuple
import av,numpy as np
FUENTE = Path(__file__).resolve().parent
S = Path.cwd() / 'salida'
MEDIOS = Path.cwd() / 'medios'
BASE = MEDIOS / 'Hipaso-Matematica-Abierta-YouTube.mp4'
MIX = MEDIOS / 'mezcla.wav'
CAPS = FUENTE.parents[2] / 'publicaciones/videos/divulgacion-hipaso/subtitulos.srt'
EDITS = MEDIOS
FINAL='Hipaso-MA-Edicion-ampliada.mp4'
T=Fraction(1,12288)
SPAN=512
FPS=24
SR=48000
TOT=37035
FF=['ffmpeg','-hide_banner','-nostdin','-v','error','-xerror','-y']
ff=lambda *p:sp.run(FF+list(p),check=True)
get=lambda *p:sp.check_output(FF+list(p))
meta=lambda src:json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-show_format','-of','json',src]))
def log(*p):print(*p,flush=True)
def vinfo(path):
 return next(v for v in meta(path)['streams'] if v['codec_type']=='video')
def vencode(n,crf):
 return ['-an','-sn','-dn','-map_metadata','-1','-map_chapters','-1','-c:v','libx264','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-r','24','-fps_mode:v','cfr','-video_track_timescale','12288','-preset','veryfast','-threads:v','4','-crf',str(crf),'-g','96','-frames:v',str(n)]
def render(src,start,stop,out,crf=15):
 n=stop-start
 m=vinfo(src)
 assert n>0 and m['r_frame_rate']=='24/1' and (m['width'],m['height'])==(1920,1080)
 color='zscale=matrixin=170m:matrix=709:rangein=limited:range=limited,' if m.get('color_space') in ('smpte170m','bt470bg') else ''
 ff('-ss','%.9f'%(start/24),'-threads','3','-i',src,'-map','0:v:0','-filter_threads','1','-vf',color+'setsar=1,settb=1/24,setpts=N',*vencode(n,crf),out)
def ensayo(d):
 d.mkdir(exist_ok=True)
 (d/'cortes.json').write_text('{"A":[115,139],"B":[323,323]}')
 for k,i,n in [('A',5800,48),('B',8070,72)]:
  render(BASE,i,i+n,d/f'{k}.mp4',15)
  ff('-ss',str(i/24),'-i',MIX,'-t',str(n/24),'-ac','1' if k=='A' else '2','-c:a','pcm_s24le',d/f'{k}.wav')
 (d/'final.srt').write_text('1\n00:00:00,100 --> 00:00:03,005\nEnsayo de montaje\n\n2\n00:00:06,300 --> 00:00:09,590\nἐσωτερικοί\n\n3\n00:00:14,070 --> 00:00:19,555\nμαθηματικοί\n')
 (d/'indices.txt').write_text(';FFMETADATA1\ntitle=Hipaso · Prueba técnica\n[CHAPTER]\nTIMEBASE=1/24\nSTART=0\nEND=115\ntitle=Original\n[CHAPTER]\nTIMEBASE=1/24\nSTART=115\nEND=480\ntitle=Pasajes\n')
Pkt=namedtuple('Pkt','pts key pos size')
def packets(path,limit=None):
 with av.open(str(path)) as f:
  v=f.streams.video[0]
  assert (v.width,v.height,v.codec_context.name,v.average_rate,v.time_base)==(1920,1080,'h264',24,T)
  n=limit or v.frames
  sps=v.codec_context.extradata; p=[]
  for q in f.demux(v):
   if q.pts is None:continue
   if len(p)==n:break
   assert q.pts%SPAN==0 and q.duration==SPAN,(path,q.pts,q.duration)
   p.append(Pkt(q.pts//SPAN,q.is_keyframe,q.pos,q.size))
  assert len(p)==n and sorted(x.pts for x in p)==list(range(n)),(len(p),n)
  assert all(i==x.pts for i,x in enumerate(p) if x.key)
  return sps,p
def documentos(d):
 if d == EDITS:
  return CAPS, FUENTE / 'capitulos.ffmeta', FUENTE / 'plan.json'
 return d / 'final.srt', d / 'indices.txt', d / 'plan.json'

def plan(d,limit,work):
 arr=json.loads((d/'cortes.json').read_text()) if d!=EDITS else None
 spec=json.loads(documentos(d)[2].read_text()) if d==EDITS else None
 if spec is not None:
  cuts={k:[spec[k]['start'],spec[k]['end']] for k in ('A','B')}
  assert arr is None or all(arr[k]==cuts[k] for k in cuts),('Diferencias entre cortes.json y plan.json',arr,cuts)
  arr=cuts
 assert arr is not None,'Se necesita cortes.json o plan.json'
 sps,original=packets(BASE,limit)
 keys=[i for i,p in enumerate(original) if p.key]+[limit]
 cursor=0;chunks=[];mix=[];cache={BASE:original};n=0
 def add(file,lo=0,hi=None):
  nonlocal n
  hi=len(cache[file]) if hi is None else hi
  if lo==hi:return
  data=cache[file][lo:hi]
  assert data[0].key and sorted(p.pts for p in data)==list(range(lo,hi))
  chunks.append((file,lo,hi,n));n+=hi-lo
 def prepare(path):
  extr,pk=packets(path)
  # The RGB->BT.709 render sets the matrix correctly but x264 leaves the
  # primaries and transfer fields as unspecified (2). Use the original
  # track's explicit BT.709 VUI (1) with identical AVC payload bytes.
  if extr!=sps and extr.replace(bytes.fromhex('5a810100a0'),bytes.fromhex('5a808080a0'))==sps:
   assert vinfo(path)['color_space']=='bt709'
   log('Señalización BT.709 del máster para',path.name)
   extr=sps
  assert extr==sps,(path,sps.hex(),extr.hex())
  cache[path]=pk
 for letter in ('A','B'):
  start,stop=arr[letter]
  vid=d/f'{letter}.mp4';wav=d/f'{letter}.wav'
  v=vinfo(vid);length=int(v['nb_frames'])
  if spec is not None:assert length==spec[letter]['frames'],(letter,length,spec[letter]['frames'])
  assert (v['width'],v['height'],v['r_frame_rate'])==(1920,1080,'24/1') and abs(float(v['duration'])-length/24)<1e-4
  wavmeta=meta(wav)['streams'][0]
  assert wavmeta['channels'] in (1,2)
  assert abs(float(wavmeta['duration'])-length/24)<.005,(wavmeta['duration'],length/24)
  assert cursor<=start<=stop<=limit
  left=keys[bisect.bisect_right(keys,start)-1];right=keys[bisect.bisect_left(keys,stop)]
  assert left>=cursor,('Cortes próximos',left,cursor)
  add(BASE,cursor,left)
  if start>left:
   clip=work/f'{letter}_L.mp4';render(BASE,left,start,clip);prepare(clip);add(clip)
  try:prepare(vid)
  except (AssertionError,AttributeError,TypeError):
   alt=work/f'{letter}_T.mp4'
   log('Adaptando inserto al perfil AVC original',letter,length)
   render(vid,0,length,alt);prepare(alt);vid=alt
  assert len(cache[vid])==length
  add(vid)
  if stop<right:
   clip=work/f'{letter}_R.mp4';render(BASE,stop,right,clip);prepare(clip);add(clip)
  mix.append((start,stop,wav,length,int(wavmeta['channels'])))
  log(f'{letter}  [{start},{stop}) → {length} fotogramas, Δ {length-(stop-start):+}, canales {wavmeta["channels"]}, GOP adicionales {start-left}+{right-stop}')
  cursor=right
 add(BASE,cursor,limit)
 assert n==limit+sum(length-(b-a) for a,b,w,length,c in mix)
 refs=[]
 for f,lo,hi,t in chunks:
  refs.extend((f,x._replace(pts=x.pts-lo+t)) for x in cache[f][lo:hi])
 assert len(refs)==n and sorted(q.pts for file,q in refs)==list(range(n))
 return refs,mix,chunks,sps
def video(refs,dst):
 with contextlib.ExitStack() as stack:
  original=stack.enter_context(av.open(str(BASE)))
  vs=original.streams.video[0]
  hs={file:stack.enter_context(file.open('rb')) for file in set(p for p,q in refs)}
  out=stack.enter_context(av.open(str(dst),'w',format='mp4',options={'video_track_timescale':'12288'}))
  stream=out.add_stream_from_template(vs)
  stream.time_base=T
  for i,(file,p) in enumerate(refs):
   h=hs[file];h.seek(p.pos)
   pkt=av.Packet(h.read(p.size));pkt.stream=stream;pkt.time_base=T
   pkt.pts=p.pts*SPAN;pkt.dts=(i-2)*SPAN;pkt.duration=SPAN;pkt.is_keyframe=p.key
   out.mux(pkt)
def audiofilter(mix,limit):
 sequence=['[0:a]asplit=3[ma0][ma1][ma2]']
 cursor=0
 for i,(a,b,w,n,c) in enumerate(mix):
  sequence.append(f'[ma{i}]atrim=start_sample={cursor*2000}:end_sample={a*2000},asetpts=N/SR/TB[base{i}]')
  copy='pan=stereo|c0=c0|c1=c0,' if c==1 else ''
  sequence.append(f'[{i+1}:a]aresample=48000,{copy}apad=whole_len={n*2000},atrim=end_sample={n*2000},asetpts=N/SR/TB[ins{i}]')
  cursor=b
 sequence.append(f'[ma2]atrim=start_sample={cursor*2000}:end_sample={limit*2000},asetpts=N/SR/TB[base2]')
 sequence.append('[base0][ins0][base1][ins1][base2]concat=n=5:v=0:a=1,asetpts=N/SR/TB[voz]')
 return ['-i',MIX,'-i',mix[0][2],'-i',mix[1][2],'-filter_complex_threads','1','-filter_complex',';'.join(sequence)]
def audio_cache(mix,limit,work):
 opts=['-map','[voz]','-c:a','aac','-profile:a','aac_low','-b:a','256k','-ar','48000','-ac','2',
       '-bsf:a',"noise=drop='lt(pts,0)'",'-use_editlist','0','-movie_timescale','48000']
 stamp=hashlib.sha256(repr((audiofilter(mix,limit),opts,limit,MIX.stat().st_mtime_ns)).encode())
 for a,b,w,n,c in mix:stamp.update(w.read_bytes())
 destination=work/('mezcla-'+stamp.hexdigest()[:16]+'.m4a')
 if not destination.is_file():
  tmp=work/f'temporal-{os.getpid()}.m4a'
  ff(*audiofilter(mix,limit),*opts,tmp)
  tmp.replace(destination)
  log('AAC preparado',destination.name)
 else:log('AAC recuperado de caché',destination.name)
 m=meta(destination)['streams'][0]
 assert m['start_pts']==0 and m['duration_ts']==2000*(limit+sum(n-(b-a) for a,b,w,n,c in mix)),m
 return destination
def master(video,mix,limit,d,final):
 audio=audio_cache(mix,limit,final.parent)
 ff('-i',video,'-i',audio,'-i',documentos(d)[0],'-f','ffmetadata','-i',documentos(d)[1],
    '-map','0:v:0','-map','1:a:0','-map','2:s:0','-map_metadata','3','-map_chapters','3',
    '-c:v','copy','-video_track_timescale','12288','-c:a','copy',
    '-c:s','mov_text','-metadata:s:a:0','language=spa','-metadata:s:s:0','language=spa','-metadata:s:s:0','handler_name=Español',
    '-disposition:s:0','0','-use_editlist','0','-movflags','+faststart+negative_cts_offsets',final)
def verify(path,d,mix,limit,refs,sps):
 n=len(refs)
 info=meta(path)
 vs,as_,ss=info['streams'][:3]
 log('Duraciones',[(s['codec_name'],s.get('start_time'),s.get('duration'),s.get('nb_frames')) for s in (vs,as_,ss)], 'capítulos',len(info['chapters']))
 assert vs['duration_ts']==n*512 and as_['duration_ts']==n*2000,(vs['duration_ts'],n*512,as_['duration_ts'],n*2000)
 assert all(q['start_pts']==0 for q in [vs,as_,ss])
 assert vs['codec_name']=='h264' and vs['field_order']=='progressive' and vs['pix_fmt']=='yuv420p' and vs['profile']=='High'
 assert all(vs[k]=='bt709' for k in ('color_space','color_transfer','color_primaries'))
 assert as_['sample_rate']=='48000' and as_['channels']==2 and as_['profile']=='LC' and ss['codec_name']=='mov_text' and ss['tags']['language']=='spa'
 raw=documentos(d)[1].read_text()
 caps=raw.split('[CHAPTER]')[1:]
 assert len(info['chapters'])==len(caps)>0
 for c,e in zip(info['chapters'],caps):
  ar=dict(x.split('=',1) for x in e.strip().splitlines() if '=' in x)
  for k in ['start','end']:
   assert abs(float(c[k+'_time'])-int(ar[k.upper()])*Fraction(ar['TIMEBASE']))<.0011
 assert abs(float(info['chapters'][-1]['end_time'])-n/24)<.002
 srt=get('-i',path,'-map','0:s:0','-f','srt','-').decode().strip().splitlines()
 assert srt==documentos(d)[0].read_text().strip().splitlines(),'SRT'
 with path.open('rb') as h:
  header=h.read(4*1024**2)
  assert header.index(b'moov')<header.index(b'mdat') and b'elst' not in header[:header.index(b'mdat')]
 vsp,tr=packets(path)
 assert vsp==sps and len(tr)==n
 with contextlib.ExitStack() as stack:
  hs={file:stack.enter_context(file.open('rb')) for file in set(p for p,q in refs)}
  target=stack.enter_context(path.open('rb'))
  for i,((f,p),q) in enumerate(zip(refs,tr)):
   assert (p.pts,p.key,p.size)==(q.pts,q.key,q.size),(i,p,q)
   src=hs[f];src.seek(p.pos);target.seek(q.pos)
   assert src.read(p.size)==target.read(q.size),(i,p,q)
 log('Comprobados',n,'fotogramas,',sum(f==BASE for f,p in refs),'copiados del original. Subtítulos exactos y capítulos correctos.')
 def sample(args,stream):
  return np.frombuffer(get(*args,'-map',stream,'-ar','6000','-ac','1','-f','f32le','-'),dtype='<f4')
 wave=sample(audiofilter(mix,limit),'[voz]')
 encoded=sample(['-i',path],'0:a:0')[:len(wave)]
 assert len(wave)==len(encoded)==n*250
 def corr(a,b):
  a,b=a.astype(float),b.astype(float)
  return float(np.sum(a*b)/np.sqrt(np.sum(a*a)*np.sum(b*b)))
 c=corr(wave,encoded);log('Correlación con mezcla de referencia',round(c,8));assert c>.998
 offset=0
 for i,(a,b,w,length,channels) in enumerate(mix):
  start=a+offset;end=start+length;offset+=length-(b-a)
  for p in [start-12,start+12,(start+end)//2,end-12,end+12]:
   sl=slice(max(0,p-18)*250,min(p+18,n)*250)
   if np.std(wave[sl])>1e-4:assert corr(wave[sl],encoded[sl])>.99,(p,corr(wave[sl],encoded[sl]))
   else:assert np.std(encoded[sl])<2e-4
 log('Sincronía local correcta')
def main():
 a=argparse.ArgumentParser()
 a.add_argument('--ensayo',action='store_true');a.add_argument('--decodificar',action='store_true')
 if not __debug__: raise RuntimeError('Ejecutar con las verificaciones de Python activas')
 args=a.parse_args();t=time.time()
 if not BASE.is_file() or not MIX.is_file():
  a.error('Se necesita la película base y la mezcla en medios/. Véase el README.')
 S.mkdir(exist_ok=True)
 d,limit,out=(S/'test',384,S/'ensayo.mp4') if args.ensayo else (EDITS,TOT,S/FINAL)
 if args.ensayo:ensayo(d)
 assert meta(MIX)['streams'][0]['duration_ts']==TOT*2000
 work=S/('scratch-test' if args.ensayo else 'scratch')
 work.mkdir(exist_ok=True)
 refs,mix,chunks,sps=plan(d,limit,work)
 log('Total',len(refs),'a 24 fps =',len(refs)/24,'s')
 for f,lo,hi,n in chunks:log(f.name,lo,hi,'->',n)
 video(refs,work/'imagen.mp4')
 log('Imagen copia exacta en',round(time.time()-t,1),'s')
 temp=work/'combinado.mp4'
 master(work/'imagen.mp4',mix,limit,d,temp)
 verify(temp,d,mix,limit,refs,sps)
 if args.decodificar:ff('-threads','5','-i',temp,'-map','0:v:0','-map','0:a:0','-f','null','-')
 temp.replace(out)
 (work/'imagen.mp4').unlink()
 log('OK',out,out.stat().st_size,'bytes,',round(time.time()-t,1),'s')
if __name__=='__main__':main()
