"""Pausas de la revisión discursiva. Todas las marcas de entrada se dan en segundos."""
from pathlib import Path
import numpy as np, subprocess as sp, re, json
aqui=Path(__file__).resolve().parent
dest=aqui.parent/'insertos'
toma=aqui.parent/'medios/discurso1.mp3'
S=48000
x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',toma,'-ar',str(S),'-ac','1','-f','f32le','-']),dtype='f4').copy()
def medida(y):
 raw=sp.run(['ffmpeg','-nostats','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','-','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],input=y.tobytes(),stderr=sp.PIPE,check=True).stderr.decode().split('Summary:')[-1]
 return [float(re.search(r'\b'+k+r':\s+(-?\d+\.\d+)',raw).group(1)) for k in ('I','Peak')]
plan=dict(T=dict(start=8348,end=8899,frames=1319),C=dict(start=37526,end=37526,frames=1536),F=dict(start=39018,end=39271,frames=253))
(dest/'plan.json').write_text(json.dumps(plan,indent=2)+'\n')
T=[(.02,2.74,'Pero fíjense en que,|cuando lo expulsaron,'),
(2.9,4.58,'este hombre seguía vivo.'),
(4.85,8.36,'De manera que, si sus compañeros|le levantaron una tumba,'),
(8.55,11.22,'tendría que tratarse|de una tumba simbólica.'),
(11.64,14.67,'Y creo que las dos palabras|que mejor nos ayudan a entender'),
(14.76,16.53,'qué significaba esa tumba'),
(16.71,18.88,'son las que acabamos de leer en Jámblico.'),
(19.37,20.23,'«Como si».'),
(20.83,22.34,'Le levantaron una tumba'),
(22.47,24.91,'«como si aquel que había sido|su compañero'),
(25.0,27.64,'hubiese abandonado la vida|entre los hombres».'),
(28.22,31.12,'Piensen que hasta hacía muy poco|habían vivido juntos,'),
(31.22,33.0,'habían estudiado juntos.'),
(33.36,35.62,'Pero al revelar a los de fuera|una enseñanza'),
(35.71,38.47,'que el círculo de los iniciados|guardaba en secreto,'),
(38.68,41.04,'había perdido su lugar en la comunidad.'),
(41.35,43.99,'Y para sus compañeros,|desde ese momento,'),
(44.15,45.84,'era como si hubiese muerto.'),
(46.5,48.16,'Jámblico nos cuenta algo parecido'),
(48.22,51.13,'de los candidatos que no eran|admitidos en la escuela.')]
C=[(51.88,54.21,'Si volvemos ahora a la historia del barco,'),
(54.4,57.89,'¿cuál habría sido, a fin de cuentas,|el crimen de Hipaso?'),
(58.56,61.05,'En el pasaje en que Jámblico|nos da su nombre,'),
(61.18,63.44,'lo que Hipaso había hecho|era dar a conocer'),
(63.52,66.24,'cómo se construye el dodecaedro regular.'),
(66.72,70.26,'En cambio, cuando nos cuenta que|a un hombre le levantaron una tumba'),
(70.34,72.84,'por haber divulgado la inconmensurabilidad,'),
(73.0,74.74,'nos dice a quiénes se la enseñó,'),
(74.87,76.89,'pero no nos dice cómo se llamaba.'),
(77.42,80.79,'Ahora bien, ¿cómo iban a exigirle|que guardara el secreto'),
(80.88,82.91,'si ellos mismos lo desconocían?'),
(83.36,85.22,'Los pitagóricos de ese relato'),
(85.3,88.0,'ya conocían las magnitudes|inconmensurables.'),
(88.36,91.05,'De modo que, por lo que podemos|leer en Jámblico,'),
(91.19,93.59,'a este hombre no le reprochaban|haber destruido'),
(93.69,95.63,'la visión pitagórica del mundo.'),
(95.93,99.27,'Lo que le reprochaban era que|se lo hubiese explicado a quienes,'),
(99.37,100.9,'en palabras de Jámblico,'),
(101.02,104.07,'«no eran dignos de participar|de las enseñanzas».'),
(104.51,106.82,'Es decir, a los no iniciados,'),
(107.0,110.02,'a los que quedaban fuera del círculo|de los esōterikoí,'),
(110.26,111.16,'los de dentro.')]
ajT=[(4.61,.24),(8.47,.10),(11.44,.41),(18.98,.27),(20.55,.43),(27.93,.44),(33.16,.24),(40.99,.20),(46.15,.33)]
ajC=[(54.25,.11),(58.13,.32),(66.43,.40),(72.92,.08),(77.14,.43),(83.10,.53),(88.16,.26),(95.72,.32),(100.88,.14),(104.26,.30),(106.89,.18),(110.13,.14)]
def stamp(f):
 n=round(f*1000/24);return '00:%02d:%02d,%03d'%(n//60000,n//1000%60,n%1000)
for k,n,ini,fin,pre,adds,subs in [('T',1319,0,51.39,.45,ajT,T),('C',1536,51.63,len(x)/S,.2,ajC,C)]:
 parts=[np.zeros(round(pre*S),'f')];start=round(ini*S)
 for center,delta in adds:
  i=round(center*S)
  j=i-40*48
  ix=np.argmin(np.mean(x[j:j+8*480].reshape(-1,480)**2,axis=1))
  nuevo=j+480*ix+240
  ramp=np.sin(np.linspace(0,np.pi/2,480,dtype='f'))**2
  x[nuevo-480:nuevo]*=ramp[::-1];x[nuevo:nuevo+480]*=ramp
  parts.extend([x[start:nuevo],np.zeros(round(delta*S),'f')]);start=nuevo
 parts.append(x[start:round(fin*S)])
 y=np.concatenate(parts); y[:1500]*=np.linspace(0,1,1500);y[-1500:]*=np.linspace(1,0,1500)
 print(k,'cola', (n*2000-len(y))/S, flush=True)
 y=np.pad(y,(0,n*2000-len(y)))
 loud,pk=medida(y)
 y*=np.float32(10**((-18.9-loud)/20));sel=abs(y)>.74
 y[sel]=np.sign(y[sel])*(.74+.105*np.tanh((abs(y[sel])-.74)/.105))
 print('nivel',loud,pk,medida(y),'limitadas',sel.sum())
 sp.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-c:a','pcm_s24le',dest/(k+'.wav')],input=y.tobytes(),check=True)
 def f(t):return round(24*(t-ini+pre+sum(b for a,b in adds if a<t)))
 caps=[(f(i),f(j),txt.replace('|','\n')) for i,j,txt in subs]
 assert all(a<b<c and b<=n for (a,b,_),(c,_,_) in zip(caps,caps[1:]+[(n,0,'')]))
 (dest/(k+'.srt')).write_text(''.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{txt}\n\n' for i,(a,b,txt) in enumerate(caps,1)))
 (dest/(k+'.json')).write_text(json.dumps(caps,ensure_ascii=False,indent=1))
 print('inicio de cada frase', [round(i/24,2) for i,j,t in caps])
