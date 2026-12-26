from escenario import *
from paridad import cuadrado
PHI=(1+5**.5)/2
O=V(-3.36,-.812)
R=2.29
def ring(center,r,alpha=0):
 return np.array([center+r*V(np.cos(PI/2+(1-i)*TAU/5+alpha),np.sin(PI/2+(1-i)*TAU/5+alpha)) for i in range(5)])
ABCDE=ring(O,R)
A,B,C,D,E=ABCDE
P=A+(C-A)/PHI
S=np.linalg.norm(A-B)
DIAG=np.linalg.norm(A-C)
RES=DIAG-S
assert abs(np.linalg.norm(P-C)-RES)<1.e-7
assert abs(np.linalg.norm(P-B)-RES)<1.e-7
RHS=3.00
def lab(s,k,offset,size=.424,c=INK):
 return eq(s,*(k+v2(offset))[:2],size,c)
def ringname(i):
 return lab('ABCDE'[i],ABCDE[i],(-.31,.28) if i==0 else [None,(0,.30),(.31,.22),(.16,-.31),(-.16,-.31)][i])
def point(f,t,end,p,c=INK,r=.055):f.add(t,end,dot(p,r,c),'grow',d=.25,z=7)
def arr(f,t,end,s,y,sz=.59,c=INK,d=.51,x=RHS):
 f.add(t,end,eq(s,x,y,sz,c,5.98),'rise',d=d,z=6)
def desc(f,t,end,s,y,sz=27,c=INK,ital=False,x=RHS):
 f.add(t,end,word(s,x,y,sz,c,5.97,italic=ital),'rise',d=.55,z=6)
def cap(f,t,end,s,y,x=RHS):
 f.add(t,end,small(s,x,y,19,BLUE,5.98),'rise',d=.5,z=6)
def arc(f,t,end,a,b,c,s,r=.5,d=.87,col=OCHRE,later=None,sz=.35,w=3.5):
 f.stroke(t,end,angle(a,b,c,r,col,w),d=.49,z=5)
 if s:f.add(later or t+.25,end,anglelabel(a,b,c,s,d,col,sz),d=.4,z=6)
def edge(f,t,end,a,b,c=OCHRE,w=5.2,d=.66,z=4):
 f.stroke(t,end,line(a,b,c,w),d=d,z=z)
def shade(f,t,end,pts,c=TEAL,alpha=.15):
 f.add(t,end,shape(pts,c,alpha),d=.49,z=1)
def pairmarks(f,t,end,a,b,c,col=TEAL,n=1,position=.5):
 for i,(u,v) in enumerate([(a,b),(b,c)]):
  f.add(t+i*.19,end,ticks(u,v,col,n,.20,position if i==0 else 1-position),'grow',d=.35,z=6)
def solid(t):
 # Four coaxial rings of a Euclidean regular dodecahedron. Orthogonal projection.
 u=ease((t-1173.25)/4.44)
 v=ease((t-1178.28)/1.67)
 fade=ease((t-1177.52)/.77)
 alpha=(-.65+1.05*u)*(1-u);beta=.67*(1-u);gamma=.72*(u-1)
 c,s=np.cos,np.sin
 rz=np.array([[c(gamma),-s(gamma),0],[s(gamma),c(gamma),0],[0,0,1.]])
 rx=np.array([[1.,0,0],[0,c(alpha),-s(alpha)],[0,s(alpha),c(alpha)]])
 ry=np.array([[c(beta),0,s(beta)],[0,1.,0],[-s(beta),0,c(beta)]])
 mat=rz@rx@ry
 mid=lerp(V(O[0],-.61),O,v)
 q=lerp(1.42,R,v)
 S0=1/(2*PHI)
 rings=[(ring(np.array([0,0,z]),radius,ang)@mat.T)*q for radius,z,ang in [(1,1+S0,0),(PHI,S0,0),(PHI,-S0,-PI/5),(1,-1-S0,-PI/5)]]
 a,b,c,d=rings
 ff=[(a,1),(d,0)]
 for i in range(5):
  j=(i+1)%5
  ff.append((np.array((a[i],b[i],c[i],b[j],a[j])),0))
  ff.append((np.array((d[i],c[i],b[j],c[j],d[j])),0))
 obj=VGroup()
 for ps,top in sorted(ff,key=lambda ff:np.mean(ff[0][:,2])):
  n=np.cross(ps[1]-ps[0],ps[2]-ps[1]);n/=np.linalg.norm(n)
  if np.dot(n,np.mean(ps,axis=0))<0:n=-n
  if n[2]<.001:continue
  light=np.clip(.5+.37*n[0]+.31*n[1]+.16*n[2],0,1)
  col=interpolate_color(ManimColor('#72A09B'),ManimColor('#E3EBD9'),light)
  if not top and fade>=1:continue
  if top:
   fill=interpolate_color(col,ManimColor(SAND),ease((t-1175.96)/.87))
   stroke=interpolate_color(ManimColor(INK),ManimColor(OCHRE),ease((t-1176.25)/.9))
  else:
   fill=interpolate_color(col,ManimColor(PAPER),fade);stroke=interpolate_color(ManimColor(INK),ManimColor(PAPER),fade)
  flat=ps.copy();flat[:,2]=0
  obj.add(shape(flat+mid,fill,1,stroke,3.3))
 return obj
def star(vertices,col=BLUE,w=3):
 return poly(vertices[[0,2,4,1,3]],col,w)
def opening(f):
 f.title(f.start,1173.11,'La elección de la figura')
 cuadrado(f,f.start,1173.1,lag=-.08)
 desc(f,1170.66,1173.18,'¿Por qué un cuadrado?',-.47,36,OCHRE,True)
 f.title(1173.15,1190.58,'Una cara del dodecaedro')
 f.dynamic(1173.2,1180.18,solid,d=.43,out=.3,z=2)
 cap(f,1174.0,1179.89,'JÁMBLICO    /    § 88',.74)
 desc(f,1175.01,1179.88,'Doce caras pentagonales',-.23,32,INK)
 desc(f,1177.49,1179.89,'Conservemos una.',-1.33,30,OCHRE,True)
 f.add(1179.76,1182,shape(ABCDE,OCHRE,.14),d=.42,z=1)
 f.add(1179.76,1211.66,poly(ABCDE,INK,4),d=.37,z=2)
 # Pentagram and its homothetic copies
 f.stroke(1180.43,1195.99,star(ABCDE,BLUE,3.7),d=2.27)
 smallp=ring(O,R/(PHI**2),PI/5)
 f.add(1183.45,1190.62,shape(smallp,OCHRE,.30),d=.73,z=1)
 f.stroke(1183.78,1190.53,poly(smallp,OCHRE,4.7),d=1.33,z=4)
 desc(f,1184.24,1190.54,'Otro pentágono regular',.49,32)
 f.stroke(1186.87,1190.61,star(smallp,OCHRE,2.8),d=1.54,z=4)
 f.stroke(1188.4,1190.59,star(ring(O,R/(PHI**4)),OCHRE,1.65),d=.87,z=4)
 desc(f,1187.53,1190.54,'La misma construcción',-.5,26,GRAY,True)
 desc(f,1188.3,1190.54,'a una escala menor',-1.05,26,GRAY,True)
 f.title(1190.73,1211.65,'El lado y la diagonal')
 cap(f,1191.04,1196.13,'¿UNA MEDIDA COMÚN?',.88)
 edge(f,1191.49,1196.18,A,B,TEAL,7)
 edge(f,1192.42,1196.18,A,C,OCHRE,7)
 for i,(p,q,c,s) in enumerate([(A,B,TEAL,'s'),(A,C,OCHRE,'d')]):
  start=1191.64+i*.94;y=-.04-1.11*i
  a=V(.71,y);b=a+V(np.linalg.norm(q-p),0)
  def shift(t,st=start,P=p,Q=q,a=a,b=b,c=c):
   u=ease((t-st)/1.06)
   return line(lerp(P,a,u),lerp(Q,b,u),c,5.2)
  f.dynamic(start,start+1.06,shift,d=.1,out=0)
  f.add(start+1.06,1196.21,line(a,b,c,5.2),d=0,z=4)
  f.add(start+.76,1196.25,eq(s,.31,y,.54,c),d=.49)
 edge(f,1196.24,1211.65,A,C,OCHRE,4.1,.86)
 edge(f,1197.32,1211.65,B,D,TEAL,4.1,.86)
 desc(f,1196.62,1199.5,'Bastan dos diagonales.',-.25,33,INK)
 for i,t in enumerate([1201.4,1202.16,1202.82,1203.59,1204.27]):
  point(f,t,1339.99,ABCDE[i])
  f.add(t,1339.99,ringname(i),'rise',d=.38,z=8)
 cap(f,1200.01,1211.57,'PENTÁGONO REGULAR',1.21)
 arr(f,1201.49,1211.57,r'ABCDE',.27,.73)
 arr(f,1206.41,1211.57,r'AC\,\cap\,BD',-1.03,.64)
 point(f,1209.32,1222.26,P,OCHRE,.07)
 f.add(1209.4,1222.26,lab('P',P,(-.22,-.36),.42,OCHRE),d=.4,z=7)
 arr(f,1209.48,1211.57,r'=\{P\}',-1.96,.65,OCHRE)

def geometry(f):
 f.title(1211.74,1242.78,'Los ángulos del pentágono')
 f.add(1211.35,1339.99,poly(ABCDE,WEAK,3.4),d=.36,z=2)
 f.add(1211.55,1222.25,line(B,D,WEAK,2.6),d=.38,z=2)
 shade(f,1211.64,1222.23,[A,B,C])
 f.stroke(1211.72,1222.22,poly([A,B,C],INK,4.6),d=1.19,z=3)
 cap(f,1211.78,1222.24,'TRIÁNGULO   ABC',1.28)
 edge(f,1214.17,1222.22,A,B,TEAL,5.6,.64)
 edge(f,1214.56,1222.22,B,C,TEAL,5.6,.64)
 pairmarks(f,1214.63,1222.23,A,B,C)
 arr(f,1214.76,1222.24,'AB=BC',.36,.68,BLUE)
 arc(f,1216.95,1222.27,A,B,C,'?',.59,.94,OCHRE,1220.64,.42)
 arr(f,1218.43,1222.27,r'\angle ABC',-.79,.67)
 arr(f,1220.63,1222.27,r'?',-1.80,.76,OCHRE)
 # Fan from A: ABC, ACD, ADE.
 f.add(1222.29,1235.06,poly(ABCDE,INK,3.9),d=.39)
 for i,p in enumerate([C,D]):
  edge(f,1222.82+i*.91,1235.04,A,p,INK,3.6,.8)
 for i,(p,q,c,cc) in enumerate([(B,C,TEAL,BLUE),(C,D,OCHRE,OCHRE),(D,E,OLIVE,GRAY)]):
  shade(f,1223.07+i*.88,1235,[A,p,q],c,.17)
  ctr=(A+p+q)/3
  f.add(1223.39+i*.88,1235,eq(str(i+1),*ctr[:2],.47,cc),z=5)
 cap(f,1225.49,1234.98,'TRES TRIÁNGULOS',1.40)
 arr(f,1227.09,1234.98,r'3\cdot180^{\circ}=540^{\circ}',.52,.61)
 for i,p in enumerate(ABCDE):
  f.stroke(1228.82+i*.45,1235,angle(ABCDE[(i-1)%5],p,ABCDE[(i+1)%5],.43,BLUE,4.7),d=.4,z=4)
 cap(f,1229.97,1234.98,'CINCO ÁNGULOS IGUALES',-.54)
 arr(f,1230.97,1234.98,r'\frac{540^{\circ}}{5}',-1.62,.81,INK,x=2.13)
 arr(f,1232.4,1234.98,r'=108^{\circ}',-1.62,.61,OCHRE,x=4.26)
 # Now ABC is an isosceles triangle again.
 shade(f,1235.04,1242.85,[A,B,C])
 f.add(1235.03,1242.91,poly([A,B,C],INK,4),d=.35,z=3)
 pairmarks(f,1235.29,1242.9,A,B,C,INK)
 arc(f,1235.06,1242.91,A,B,C,'108^\\circ',.52,.88,OCHRE,sz=.38)
 cap(f,1235.26,1242.88,'ÁNGULOS DE LA BASE',1.34)
 arr(f,1235.72,1242.88,r'180^{\circ}-108^{\circ}=72^{\circ}',.33,.57)
 arr(f,1238.27,1242.88,r'72^{\circ}\div 2=36^{\circ}',-.76,.62,BLUE)
 arc(f,1239.35,1242.9,C,A,B,'36^\\circ',.61,1.14,BLUE,sz=.35)
 arc(f,1240.75,1242.9,B,C,A,'36^\\circ',.61,1.14,BLUE,sz=.35)
 arr(f,1240.73,1242.9,r'\angle BAC=\angle ACB',-1.98,.48,INK)
def map_triangle(f,a,b,pts,target,col):
 # Rigidly extract a copy of the inscribed triangle to compare side lengths.
 pts=np.array(pts);target=np.array(target)
 d0=pts[2]-pts[0];d1=target[2]-target[0]
 delta=math.atan2(d1[1],d1[0])-math.atan2(d0[1],d0[0])
 center=pts.mean(axis=0);dest=target.mean(axis=0)
 def tween(t):
  v=ease((t-a)/1.14)
  co,si=np.cos(delta*v),np.sin(delta*v)
  rot=np.array([[co,si,0],[-si,co,0],[0,0,1]])
  return shape((pts-center)@rot+lerp(center,dest,v),col,.16,col,3.4)
 f.dynamic(a,a+1.14,tween,d=.14,out=0,z=4)
 f.add(a+1.14,b,shape(target,col,.16,col,3.4),d=0,z=4)

def extracted(f,t,end,with_sides=True):
 # Same scale as both triangles in the left diagram, no change of size.
 y0=-.04;y1=-1.18
 p0=V(RHS-DIAG/2,y0);p2=V(RHS+DIAG/2,y0);p1=V(RHS,y0+B[1]-A[1])
 q0=V(RHS-S/2,y1);q2=V(RHS+S/2,y1);q1=V(RHS,y1-(B[1]-A[1])/PHI)
 map_triangle(f,t,end,[A,B,C],[p0,p1,p2],BLUE)
 map_triangle(f,t+.53,end,[B,P,C],[q0,q1,q2],OCHRE)
 for i,(pt,off,sy) in enumerate([(p0,(-.25,-.15),'A'),(p1,(0,.28),'B'),(p2,(.25,-.15),'C'),(q0,(-.24,.02),'B'),(q1,(0,-.29),'P'),(q2,(.24,.02),'C')]):
  f.add(t+1.14+.53*(i>=3),end,lab(sy,pt,off,.354),d=.45,z=6)
 if with_sides:
  edge(f,1264.05,end,p0,p2,OCHRE,6,.91,5)
  edge(f,1266.82,end,q0,q2,TEAL,6,.83,5)
  f.add(1265.23,end,lab('d',p0,(.5,-.31),.42,OCHRE),d=.46,z=6)
  f.add(1267.84,end,lab('s',q0,(.5,.27),.42,BLUE),d=.46,z=6)
  edge(f,1270.66,end,p1,p2,TEAL,6,.77,5)
  f.add(1271.5,end,lab('s',(p1+p2)/2,(.24,.23),.43,BLUE),d=.48,z=6)
  edge(f,1274.42,1277.27,q1,q0,OCHRE,6,.7,5)
  edge(f,1274.58,end,q1,q2,OCHRE,6,.76,5)
  f.add(1277.23,end,lab('PC',(q1+q2)/2,(.46,-.27),.37,OCHRE),d=.48,z=6)

def semejantes(f):
 f.title(1242.96,1260.75,'El triángulo pequeño')
 f.add(1242.8,1339.99,line(A,C,WEAK,2.8),d=.3,z=2)
 f.stroke(1242.96,1339.99,line(B,D,WEAK,2.8),d=.55,z=2)
 point(f,1243.18,1339.99,P,OCHRE,.065)
 f.add(1243.38,1339.99,lab('P',P,(-.24,-.36),.41,OCHRE),d=.5,z=7)
 shade(f,1243.31,1256.43,[B,P,C],OCHRE,.16)
 f.stroke(1243.48,1256.5,poly([B,P,C],INK,4.1),d=1.79,z=3)
 cap(f,1243.36,1256.29,'TRIÁNGULO   BPC',1.32)
 edge(f,1247.01,1249.28,C,A,BLUE,3.3,.67)
 arc(f,1246.91,1256.44,B,C,P,r'36^\circ',.48,.91,BLUE,sz=.323)
 arr(f,1247.47,1256.39,r'\angle BCP=36^{\circ}',.34,.56,BLUE)
 edge(f,1250.42,1256.47,B,C,TEAL,5,.71)
 edge(f,1251.89,1256.47,B,D,TEAL,4.1,.88)
 arc(f,1252.6,1260.82,P,B,C,r'36^\circ',.5,.87,OCHRE,1254.36,.325)
 arr(f,1254.29,1256.39,r'\angle PBC=36^{\circ}',-.66,.56,OCHRE)
 shade(f,1256.43,1260.82,[B,C,D],TEAL,.13)
 f.stroke(1256.47,1260.83,poly([B,C,D],INK,3.8),d=.92,z=3)
 pairmarks(f,1257.23,1260.85,B,C,D,BLUE)
 arc(f,1257.54,1260.81,B,C,D,None,.5,.92,BLUE)
 arc(f,1258.05,1260.81,C,D,B,r'36^\circ',.5,.91,OCHRE,sz=.33)
 cap(f,1256.54,1260.84,'TRIÁNGULO   BCD',1.34)
 arr(f,1256.96,1260.82,r'BC=CD',.47,.57,BLUE)
 arr(f,1257.59,1260.81,r'\angle BCD=108^{\circ}',-.55,.55)
 arr(f,1258.49,1260.81,r'\angle CBD=36^{\circ}',-1.55,.56,OCHRE)
 f.title(1260.85,1279.88,'Dos triángulos semejantes')
 shade(f,1260.93,1279.92,[A,B,C],TEAL,.14)
 f.add(1260.93,1279.92,poly([A,B,C],BLUE,3.8),z=3)
 shade(f,1261.23,1279.92,[B,P,C],OCHRE,.21)
 f.add(1261.29,1279.92,poly([B,P,C],OCHRE,3.8),z=4)
 extracted(f,1261.04,1279.94)
 edge(f,1264.1,1266.72,A,C,OCHRE,6.2,.84,6)
 edge(f,1266.79,1269.89,B,C,TEAL,6.2,.83,6)
 edge(f,1270.61,1273.71,B,C,TEAL,6.2,.85,6)
 edge(f,1277.17,1279.89,P,C,OCHRE,7,.88,6)
def resta(f):
 f.title(1280.02,1305.38,'Dos ángulos iguales')
 shade(f,1280.33,1305.4,[A,B,P],TEAL,.16)
 f.stroke(1280.39,1305.42,poly([A,B,P],INK,4),d=1.38,z=3)
 cap(f,1280.4,1295.16,'TRIÁNGULO   ABP',1.44)
 arc(f,1283.52,1295.22,P,A,B,r'36^\circ',.46,.92,BLUE,sz=.32)
 arr(f,1283.61,1295.18,r'\angle BAP=36^{\circ}',.46,.54,BLUE)
 arc(f,1286.53,1289.99,A,B,C,None,.74,.92,OLIVE)
 arc(f,1288.04,1290.12,P,B,C,None,.48,.92,OCHRE)
 arr(f,1286.76,1295.16,r'108^{\circ}-36^{\circ}',-.52,.54)
 arc(f,1289.97,1298.26,A,B,P,r'72^\circ',.42,.72,OCHRE,sz=.347)
 arr(f,1290.21,1295.16,r'=72^{\circ}',-1.28,.62,OCHRE)
 arc(f,1292.1,1298.26,B,P,A,r'72^\circ',.38,.68,OCHRE,sz=.347)
 arr(f,1292.22,1295.17,r'180^{\circ}-36^{\circ}-72^{\circ}=72^{\circ}',-2.42,.46,OCHRE)
 desc(f,1295.41,1305.46,'A ángulos iguales,',1.25,31)
 desc(f,1296.76,1305.46,'lados opuestos iguales.',.62,31,INK)
 # Equal-side ticks are only introduced after identification of both angles.
 for i,(p,q) in enumerate(((A,P),(A,B))):
  edge(f,1298.2+i*.81,1305.42,p,q,TEAL,5.9,.88,5)
  f.add(1298.71+i*.86,1305.42,ticks(p,q,BLUE,2,.2),'grow',d=.41,z=6)
 arr(f,1300.06,1305.39,r'AP=AB',-.57,.78,BLUE)
 arr(f,1302.31,1305.39,r'AP=s',-1.93,.74,BLUE)
 f.title(1305.54,1311.23,'El sobrante')
 edge(f,1305.64,1311.29,P,C,OCHRE,6.6,.75,5)
 edge(f,1306.18,1311.29,A,P,TEAL,6.6,.84,5)
 f.add(1305.9,1311.28,lab('s',(A+P)/2,(0,.29),.49,BLUE),d=.51,z=6)
 f.add(1306.29,1311.28,lab('PC',(P+C)/2,(0,.30),.39,OCHRE),d=.51,z=6)
 cap(f,1305.56,1311.26,'LA DIAGONAL  AC',1.28)
 a=V(.81,.42);b=a+V(S,0);c=b+V(RES,0)
 edge(f,1306.19,1311.24,a,c,INK,4,.81)
 f.add(1306.59,1311.25,lab('d',(a+c)/2,(0,.32),.42,INK),d=.33,z=6)
 a,b,c=[p+DOWN*.74 for p in (a,b,c)]
 edge(f,1307.22,1311.28,a,b,TEAL,6,.72)
 edge(f,1307.93,1311.28,b,c,OCHRE,6,.46)
 point(f,1307.82,1311.27,b,INK,.052)
 f.add(1307.57,1311.29,lab('s',(a+b)/2,(0,-.29),.46,BLUE),d=.46,z=6)
 f.add(1308.08,1311.29,lab('PC',(b+c)/2,(0,-.29),.4,OCHRE),d=.46,z=6)
 arr(f,1308.7,1311.25,r'PC=d-s',-1.83,.73,OCHRE)
 # The ratio is first displayed in terms of the corresponding vertices,
 # then the lengths take their place, while the original diagram remains.
 f.title(1311.35,1325.51,'Una proporción')
 shade(f,1311.47,1325.55,[A,B,C],TEAL,.14)
 f.add(1311.5,1325.55,poly([A,B,C],BLUE,4.1),z=3)
 shade(f,1311.69,1325.56,[B,P,C],OCHRE,.23)
 f.add(1311.89,1325.55,poly([B,P,C],OCHRE,3.9),z=4)
 arr(f,1311.72,1325.53,r'ABC\sim BPC',1.28,.60,INK)
 arr(f,1313.76,1325.53,r'\frac{AC}{BC}=\frac{BC}{PC}',-.10,.80)
 edge(f,1316.46,1318.22,A,C,OCHRE,6.4,.69,6)
 edge(f,1317.31,1319.72,B,C,TEAL,7,.72,6)
 edge(f,1319.13,1321.42,P,C,OCHRE,7,.66,6)
 arr(f,1316.79,1325.53,r'\frac{d}{s}',-1.97,.98,BLUE,x=RHS-1.35)
 arr(f,1318.09,1325.53,r'=',-1.97,.7,INK,x=RHS-.43)
 arr(f,1318.54,1325.53,r'\frac{s}{d-s}',-1.97,.98,OCHRE,x=RHS+.82)
 f.stroke(1321.53,1325.44,line((1.17,-2.94),(4.97,-2.94),TEAL,3.1),d=1.17)
 f.title(1325.59,1339.98,'Un par más pequeño')
 shade(f,1325.71,1339.98,[B,P,C],OCHRE,.16)
 f.add(1325.71,1339.98,poly([B,P,C],INK,4),z=3)
 edge(f,1326.05,1339.98,P,C,OCHRE,6.1,.8,5)
 edge(f,1327.52,1339.98,B,C,TEAL,6.1,.83,5)
 arr(f,1326.54,1339.98,r'0<d-s<s',1.20,.69,INK)
 arc(f,1329.61,1339.98,P,B,C,None,.45,.86,OCHRE)
 arr(f,1330.24,1339.98,r'36^{\circ}\longleftrightarrow PC',.14,.45,OCHRE)
 arc(f,1332.1,1339.98,C,P,B,None,.40,.79,BLUE)
 arr(f,1332.3,1339.98,r'108^{\circ}\longleftrightarrow BC',-.62,.45,BLUE)
 desc(f,1335.03,1339.97,'Si una unidad mide d y s,',-1.73,27,INK,True)
 desc(f,1337.29,1339.98,'mide su diferencia.',-2.33,28,BLUE,True)
def rod(x,y,L,c,h=.24):
 return Rectangle(width=L,height=h,fill_color=c,fill_opacity=.25,stroke_width=2.6,stroke_color=c).move_to(V(x+L/2,y))
def copyrod(f,a,b,out,xx,y0,y1,length,col,col2):
 def morph(t):
  s=ease((t-a)/(b-a));y=lerp(y0,y1,s);L=lerp(length,length/PHI,s)
  return rod(xx,y,L,interpolate_color(ManimColor(col),ManimColor(col2),s))
 f.dynamic(a,b,morph,d=.17,out=0,z=4)
 f.add(b,out,rod(xx,y1,length/PHI,col2),d=0,z=4)
def descenso(f):
 f.title(1340.14,1369.16,'La unidad permanece fija')
 x=-5.49;r=3.89;d=6.66;s=d/PHI;u=d-s;v=s-u
 y=[1.38,.51,-.93,-1.8]
 f.add(1340.53,1368.98,rod(x,y[0],d,INK),d=.55,z=3)
 f.add(1340.73,1368.98,rod(x,y[1],s,TEAL),d=.53,z=3)
 for i,(sy,c) in enumerate([('d',INK),('s',BLUE),('s',BLUE),('r',OCHRE)]):
  f.add([1340.55,1340.77,1346.18,1349.48][i],1368.98,eq(sy,x-.43,y[i],.53,c),z=6)
 def guide(xx,y1,y2):
  return DashedLine(V(xx,y1),V(xx,y2),dash_length=.089,dashed_ratio=.58,color=OLIVE,stroke_width=1.9)
 f.add(1341.31,1369.10,rod(x+s,y[1],u,OCHRE),d=.56,z=3)
 f.add(1341.18,1343.04,eq('r=d-s',x+s+u/2,y[1]+.425,.37,OCHRE),d=.43,z=6)
 f.add(1345.94,1369.10,eq('r=d-s',x+s+u/2,y[1]+.425,.37,OCHRE),d=.43,z=6)
 cap(f,1340.78,1353.42,'MISMA PROPORCIÓN',1.37,x=r)
 arr(f,1341.75,1353.42,r'\frac{d}{s}=\frac{s}{r}',.01,.91,INK,x=r)
 f.add(1342.68,1352.78,guide(x+s,y[0]-.12,y[2]-.29),d=.41,z=2)
 copyrod(f,1342.77,1346.81,1368.98,x,y[0],y[2],d,INK,TEAL)
 copyrod(f,1342.77,1346.81,1368.98,x,y[1],y[3],s,TEAL,OCHRE)
 arr(f,1345.45,1353.42,r'd\ \longrightarrow\ s',-1.27,.53,BLUE,x=r)
 arr(f,1348.66,1353.42,r's\ \longrightarrow\ r',-2.12,.53,OCHRE,x=r)
 # One more copy of the remainder verifies the match without rescaling the ruler.
 def compare(t):
  alpha=ease((t-1349.72)/2.11)
  return rod(x+s*(1-alpha),lerp(y[1],y[3],alpha),u,OCHRE)
 f.dynamic(1349.72,1352.92,compare,d=.18,out=.41,z=6)
 # The same unit is shown independently: no finite common division is implied.
 def unit(xx,yy):
  return group(line((xx,yy),(xx+.83,yy),INK,4.8),line((xx,yy-.099),(xx,yy+.099),INK,3),line((xx+.83,yy-.099),(xx+.83,yy+.099),INK,3),eq('u',xx+.415,yy-.37,.4,INK))
 f.add(1353.62,1383.39,unit(3.5,.46),d=.56,z=6)
 cap(f,1353.59,1383.39,'UNIDAD HIPOTÉTICA',1.26,x=r)
 desc(f,1354.54,1359.03,'La unidad no cambia.',-1.09,27,BLUE,True,x=r)
 # Retrace the move of the endpoints at fixed left coordinate.
 for i,tm in enumerate([1356.19,1356.55]):
  f.stroke(tm,1358.99,DashedLine(V(x+[d,s][i],y[i]-.17),V(x+[s,u][i],y[2+i]+.19),dash_length=.098,dashed_ratio=.6,color=BLUE,stroke_width=2.5),d=1.06,z=5)
 f.add(1359.45,1368.98,guide(x+u,y[2]+.17,y[3]-.14),d=.5,z=5)
 f.add(1359.62,1368.98,guide(x+s,y[2]+.17,y[3]-.14),d=.53,z=5)
 f.add(1360.53,1368.98,rod(x+u,y[3],v,OLIVE),d=.56,z=5)
 f.add(1361.02,1368.98,eq('s-r',x+u+v/2,y[3]-.52,.42,GRAY),d=.43,z=6)
 arr(f,1361.47,1368.98,r'r\ \longrightarrow\ s-r',-.96,.49,GRAY,x=r)
 arr(f,1363.05,1368.98,r'\frac{s}{r}=\frac{r}{s-r}',-2.10,.74,INK,x=r)
 f.add(1365.42,1368.98,unit(x,-2.68),d=.46,z=6)
 f.title(1369.27,1383.34,'Una sucesión imposible')
 left=-5.07
 lengths=[d,s,u,v,v/PHI,v/PHI**2]
 for i,(w,col,name) in enumerate(zip(lengths,[INK,TEAL,OCHRE,OLIVE,GRAY,BLUE],['d','s','r','s-r','',''])):
  tm=1369.44+i*.85
  yy=1.51-i*.79
  if name:f.add(tm,1383.3,eq(name,left-.29,yy,.44,col,1.01,'right'),d=.44)
  if i==0:f.add(tm,1383.3,rod(left,yy,w,col),d=.43)
  else:copyrod(f,tm,tm+.77,1383.3,left,yy+.79,yy,lengths[i-1],([INK,TEAL,OCHRE,OLIVE,GRAY][i-1]),col)
 f.add(1374.47,1383.32,eq(r'\vdots',left+.19,-3.06,.51,GRAY),z=6)
 desc(f,1375.53,1383.34,'Número de unidades',-.68,25,GRAY,x=r)
 arr(f,1376.33,1383.35,r'N_0>N_1>N_2>\cdots',-1.49,.45,INK,x=r)
 desc(f,1377.89,1383.35,'Enteros positivos',-2.18,25,INK,True,x=r)
 f.stroke(1381.02,1383.29,line((2.06,-1.75),(5.84,-1.75),OCHRE,3.4),d=.5,z=6)
 desc(f,1381.08,1383.34,'Imposible',-2.98,29,OCHRE,x=r)
 f.title(1383.47,f.end,'El pentágono regular')
 f.add(1383.48,f.end,shape(ABCDE,TEAL,.055),d=.59,z=1)
 f.stroke(1383.48,f.end,poly(ABCDE,INK,4.1),d=.84)
 f.stroke(1384.06,f.end,star(ABCDE,WEAK,2.2),d=1.53,z=3)
 edge(f,1384.76,f.end,A,B,TEAL,6,.75,5)
 edge(f,1385.18,f.end,A,C,OCHRE,6,.91,5)
 f.add(1384.98,f.end,lab('s',(A+B)/2,(-.2,.21),.48,BLUE),d=.44,z=6)
 f.add(1385.78,f.end,lab('d',(A+C)/2,(0,-.31),.48,OCHRE),d=.47,z=6)
 desc(f,1384.82,f.end,'El lado y la diagonal',.82,32,INK)
 desc(f,1386.21,f.end,'son inconmensurables.',.03,33,BLUE,True)
 arr(f,1387.27,f.end,r'\frac{d}{s}\notin\mathbb{Q}',-1.55,.93,INK)
