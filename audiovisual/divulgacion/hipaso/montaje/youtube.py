"""Versión de subida, sin recodificar ni incluir capítulos, pistas de texto o datos."""
from montar import *
def digest(p):
 hs=[hashlib.sha256(),hashlib.sha256()]; nn=[0,0]
 with av.open(str(p)) as f:
  for stream in list(f.streams)[:2]:
   hs[stream.index].update(str(stream.time_base).encode()+stream.codec_context.extradata)
  for packet in f.demux(video=0,audio=0):
   if packet.pts is None:continue
   i=packet.stream.index
   hs[i].update(repr((packet.pts,packet.dts,packet.duration,packet.size)).encode())
   hs[i].update(packet);nn[i]+=1
 return [(n,h.hexdigest()) for n,h in zip(nn,hs)]
def remux(input_path,output_path):
 assert input_path.resolve()!=output_path.resolve() and input_path.is_file()
 tmp=output_path.with_suffix('.verificar.mp4')
 cmd=['-i',input_path,'-map','0:v:0','-map','0:a:0','-map_metadata','0','-map_chapters','-1','-c','copy','-sn','-dn','-video_track_timescale','12288','-use_editlist','0','-movflags','+faststart+negative_cts_offsets',tmp]
 ff(*cmd)
 a,b=meta(input_path),meta(tmp)
 assert len(b['streams'])==2 and not b['chapters']
 for x,y in zip(a['streams'][:2],b['streams']):
  for k in ['codec_name','profile','width','height','pix_fmt','color_range','color_space','color_transfer','color_primaries','field_order','r_frame_rate','sample_rate','channels','time_base','duration_ts','start_pts','nb_frames']:
   assert x.get(k)==y.get(k),(k,x.get(k),y.get(k))
 with tmp.open('rb') as h:
  header=h.read(4096*1024)
  assert header.index(b'moov')<header.index(b'mdat') and b'elst' not in header[:header.index(b'mdat')]
 sig=digest(input_path)
 assert sig==digest(tmp)
 log('Pistas idénticas: SHA-256 de configuración, tiempos y bytes de todos los paquetes',sig)
 tmp.replace(output_path)
 log('YouTube',output_path,output_path.stat().st_size)
if __name__=='__main__':
 if len(sys.argv)==3:remux(*map(Path,sys.argv[1:]))
 elif len(sys.argv)==1:remux(S/FINAL,S/'Hipaso-MA-YouTube.mp4')
 else:raise ValueError('Ejecutar sin parámetros o con archivo de origen y archivo de salida')
