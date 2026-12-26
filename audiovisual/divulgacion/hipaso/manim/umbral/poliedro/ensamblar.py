from compare import a,b,packets
import av,os
ini,fin=2749,2945
assert a[ini][0] and a[fin][0] and b[ini][0] and b[fin][0]
old=av.open('../../film/chapters/05.mp4')
new=av.open('cap05.mp4')
target=av.open('05.tmp.mp4','w',options={'video_track_timescale':'12288'})
v=target.add_stream_from_template(old.streams.video[0])
new_packets={p.dts//512:p for p in new.demux(video=0) if p.pts is not None}
for p in old.demux(video=0):
 if p.pts is None:continue
 n=p.pts//512
 if ini<=n<fin:
  q=new_packets[p.dts//512]
  assert ini<=q.pts//512<fin
  assert p.dts==q.dts
  p=q
 p.stream=v
 target.mux(p)
target.close();old.close();new.close()
out=packets('05.tmp.mp4')
assert all(out[n]==(b[n] if ini<=n<fin else a[n]) for n in a)
os.replace('05.tmp.mp4','../chapters/05.mp4')
print('Restored all packets outside 2749...2944')
