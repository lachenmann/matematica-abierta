import av,os
from pathlib import Path
from hashlib import sha256
def packets(path):
 c=av.open(path)
 stream=c.streams.video[0]
 dct={int((p.pts * p.time_base)*24):(p.is_keyframe,sha256(p).hexdigest(),p.dts) for p in c.demux(video=0) if p.pts is not None}
 assert sorted(dct)==list(range(3144))
 s=sha256(stream.codec_context.extradata).hexdigest()
 c.close()
 print(path,s,[n for n in dct if dct[n][0] and n>2680]);return dct
a=packets('../../film/chapters/05.mp4')
b=packets('cap05.mp4')
dif=[n for n in a if a[n]!=b[n]]
print('differing packets',len(dif),min(dif),max(dif))
print('same compressed frames before',sum(1 for n in a if n<2751 and a[n]==b[n]),'after',sum(1 for n in a if n>=2902 and a[n]==b[n]))
