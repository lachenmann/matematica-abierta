from escenario import *
def cuadrado(f,a,b,x=-3.34,y=-.50,R=1.86,lag=.25):
 p=[V(x+i*R,y+j*R) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 f.add(a,b,shape(p,TEAL,.053),d=.55)
 f.stroke(a,b,poly(p,INK,3.9),d=.95)
 f.stroke(a+.7+lag,b,line(p[0],p[2],OCHRE,5.1),d=.88)
 f.add(a+1.3+lag,b,eq('d',x-.21,y+.21,.53,OCHRE),d=.45)
 f.add(a+1.0,b,eq('s',x,y-R-.30,.56,INK),d=.45)
 f.add(a+.9,b,group(*(dot(z,.05) for z in p)),d=.48)
 return p

def intro(f):
 t=f.start
 f.title(t,1065.1,'Lo par y lo impar')
 cuadrado(f,t+.3,1065.1)
 f.add(1050.9,1065.1,small('ARISTÓTELES',.1,1.30,20,BLUE,5.6,'left'))
 f.add(1051.5,1065.1,word('Analíticos primeros  I, 23',.1,.82,23,GRAY,5.9,'left',italic=True))
 f.add(1052.1,1058.7,word('Si el lado y la diagonal',.1,-.16,31,INK,5.9,'left'),'rise')
 f.add(1053.5,1058.7,word('fueran conmensurables…',.1,-.75,31,INK,5.9,'left'),'rise')
 f.add(1055.4,1058.7,word('lo impar sería igual a lo par.',.1,-1.81,32,OCHRE,5.94,'left',italic=True),'rise',d=.75)
 f.add(1058.9,1065.1,word('¿Dónde apareció',.1,-.35,39,INK,6,'left'),'rise')
 f.add(1059.55,1065.1,word('la paridad?',.1,-1.18,39,OCHRE,6,'left',italic=True),'rise')
 f.stroke(1061,1065.1,line((.1,-1.86),(2.1,-1.86),OCHRE,2.8),d=.72)
 f.title(1065.16,1104.83,'Una fracción irreducible')
 f.add(1065.48,1072.49,word('Por reducción al absurdo',0,.44,45,INK,11.42),d=.71)
 f.stroke(1066.58,1072.49,line((-1.15,-.33),(1.15,-.33),OCHRE,2.8),d=.63)
 f.add(1067.51,1072.49,word('Reconstrucción de la demostración',0,-1.14,28,GRAY,11.44,italic=True),d=.59)

def supposition(f):
 x=-3.38;y=.51
 f.add(1072.67,1156.91,small('HIPÓTESIS',x,1.62,19,BLUE),d=.44)
 f.add(1072.98,1156.91,eq(r'\sqrt{2}\,=\,\frac{m}{n}',x,y,1.03),d=.86)
 f.add(1076.35,1156.91,word('m y n enteros positivos',x,-.63,26,GRAY,5.48,italic=True),d=.57)
 f.stroke(1078.62,1156.91,line((x-1.96,-1.13),(x+1.96,-1.13),FAINT,2.2),d=.68)
 f.add(1078.81,1156.91,eq(r'\mathrm{mcd}(m,n)=1',x,-1.79,.57,INK),d=.64,z=5)
 f.add(1080.28,1156.91,word('Sin factores comunes',x,-2.45,24,GRAY,5.5),d=.5)
 f.add(1080.66,1156.91,word('mayores que uno',x,-2.93,24,GRAY,5.5),d=.5)
 f.stroke(1082.9,1104.9,line((-.37,1.55),(-.37,-3.0),FAINT,1.5),d=.75)
 x=2.95
 f.add(1084.1,1090.34,small('SI AMBOS FUERAN PARES',x,1.42,19,OLIVE),d=.53)
 f.add(1085.04,1090.34,eq(r'\frac{2a}{2b}',x-1.25,-.21,1.06,INK),d=.71)
 f.add(1086.9,1090.34,eq(r'=',x,-.21,.78),d=.39)
 f.add(1087.47,1090.34,eq(r'\frac{a}{b}',x+1.25,-.21,1.06,TEAL),d=.55)
 f.add(1087.79,1090.34,word('Se podría dividir por dos.',x,-2.05,27,BLUE,5.8,italic=True),'rise',d=.47)
 f.add(1090.41,1093.82,eq(r'\left(\frac{m}{n}\right)^{\!2}',x-1.01,.55,.97),d=.58)
 f.add(1092.11,1093.82,eq(r'=\,2',x+.91,.55,.75,OCHRE),d=.47)
 f.add(1093.9,1104.84,eq(r'm^2\,=\,2n^2',x,.54,.91),d=.64)
 f.add(1094.32,1099.34,word('El cuadrado del numerador',x,-.8,26,GRAY,5.69),d=.52)
 f.add(1095.87,1099.34,word('es un múltiplo de dos.',x,-1.39,26,BLUE,5.69),d=.57)
 f.stroke(1099.79,1104.84,line((x-1.76,-.09),(x-.65,-.09),OCHRE,4),d=.46)
 f.add(1100.22,1104.84,eq(r'm^2\ \mathrm{es\ par}',x,-.90,.62,BLUE,5.72),d=.44)
 f.add(1102.22,1104.84,word('¿Y si m fuera impar?',x,-2.06,30,OCHRE,5.7,italic=True),'rise')
 f.stroke(1104.85,1120.67,line((-.37,1.55),(-.37,-3.0),FAINT,1.5),d=.3)
 f.add(1148.37,1156.9,box(-3.38,-1.79,4.92,.92,SAND),d=.51,z=1)

def odd(f):
 f.title(1104.89,1120.56,'El cuadrado de un impar')
 x=2.95
 f.add(1105.09,1117.5,eq(r'm\cdot m',x,1.5,.64),d=.57)
 f.add(1105.38,1117.49,small('EJEMPLO CON  m = 5',x,.83,16,OLIVE,5.4),d=.55)
 cols=[x+.84*(j-2) for j in range(5)]
 for i,cx in enumerate(cols):
  z=1105.95+i*.31
  dots=group(*(dot((cx,.30-k*.375),.105,INK) for k in range(5)))
  f.add(z,1117.49,dots,'grow',d=.53,z=3)
  f.add(1107.92+i*.43,1117.49,eq('5',cx,-1.78,.45,INK),d=.30,z=4)
  if i:f.add(1107.74+i*.43,1117.49,eq('+',cx-.42,-1.78,.34,OLIVE),d=.24)
 for i in range(2):
  cx=cols[2*i]+.42
  f.add(1111.0+i*.38,1117.49,box(cx,-.46,1.49,2.03,SEA,.86,.13),d=.50,z=1)
  f.stroke(1111.28+i*.36,1117.49,line((cx-.62,-2.13),(cx+.62,-2.13),TEAL,2.9),d=.36)
  f.add(1112.54+i*.38,1117.49,small('PAR',cx,-2.53,17,BLUE),d=.44)
 f.add(1114.88,1117.49,box(cols[4],-.46,.77,2.03,SAND,.96,.13),d=.50,z=1)
 f.add(1114.91,1117.49,group(*(dot((cols[4],.30-k*.375),.106,OCHRE) for k in range(5))),d=.48,z=4)
 f.add(1115.29,1117.49,small('IMPAR',cols[4],-2.53,17,OCHRE),d=.38)
 f.add(1117.55,1120.49,word('Si m fuera impar,',x,.78,31,INK,5.9),'rise')
 f.add(1118.04,1120.49,eq(r'm^2\ \mathrm{ser\acute{\i}a\ impar}',x,-.35,.66,OCHRE,5.75),d=.55)
 f.add(1118.56,1120.49,word('Pero su cuadrado es par.',x,-1.71,26,BLUE,5.69,italic=True),d=.39)
def even(f):
 f.title(1120.67,1156.91,'Un factor común')
 f.stroke(1120.65,1156.91,line((-.37,1.55),(-.37,-3.0),FAINT,1.5),d=.35)
 x=2.95
 f.add(1120.61,1126.64,word('El numerador es par.',x,1.05,32,INK,5.95),d=.52)
 f.add(1123.39,1126.64,eq(r'm=2k',x,-.20,.82,BLUE),d=.58)
 f.add(1124.05,1126.64,eq(r'k\ \mathrm{entero\ positivo}',x,-1.23,.44,GRAY),d=.49)
 # Two nested equalities make the substitution and division explicit.
 f.add(1126.71,1135.48,eq(r'm^2=2n^2',x,1.26,.61,GRAY),d=.42)
 f.add(1126.78,1128.21,eq(r'(2k)^2',x-1.18,-.02,.72),d=.35)
 f.add(1128.19,1135.49,eq(r'4k^2',x-1.18,-.02,.72,TEAL),d=.4)
 f.add(1129.59,1132.85,eq(r'=',x,-.02,.63),d=.42,out=0)
 symbol=eq('=',x,-.02,.63)
 f.dynamic(1132.85,1133.41,lambda t:symbol.copy().shift(DOWN*.54*ease((t-1132.85)/.56)),out=0)
 f.add(1133.41,1135.49,eq('=',x,-.56,.63),d=0)
 f.add(1130.46,1135.49,eq(r'2n^2',x+1.18,-.02,.72,OCHRE),d=.46)
 for i in [-1,1]:
  f.stroke(1132.85,1135.49,line((x+1.18*i-.72,-.56),(x+1.18*i+.72,-.56),INK,2.6),d=.56)
  f.add(1133.21,1135.49,eq(r'2',x+1.18*i,-.99,.63),d=.48)
 f.add(1135.52,1138.49,eq(r'2k^2=n^2',x,.29,.93),d=.50)
 f.stroke(1136.17,1138.49,line((x-1.55,-.31),(x-1.07,-.31),OCHRE,4.5),d=.43)
 f.add(1138.54,1146.64,eq(r'n^2=2k^2',x,.88,.88),d=.45)
 f.stroke(1139.51,1146.6,line((x+.42,.34),(x+.86,.34),OCHRE,4.5),d=.49)
 f.add(1141.18,1146.61,eq(r'n^2\ \mathrm{es\ par}',x,-.43,.55,GRAY),d=.40)
 f.add(1143.65,1146.61,word('El denominador es par.',x,-1.71,31,BLUE,5.70),'rise',d=.54)
 f.add(1146.76,1156.88,eq(r'm=2k\quad n=2\ell',x,1.15,.62,BLUE,5.82),d=.54)
 f.add(1149.15,1156.88,eq(r'\frac{m}{n}\,=\,\frac{2k}{2\ell}',x,-.29,.97),d=.61)
 f.add(1151.83,1156.88,eq(r'\frac{m}{n}\,=\,\frac{k}{\ell}',x,-2.10,.86,OCHRE),d=.67)
 f.title(1157.02,1167.57,'La contradicción')
 cuadrado(f,1157,1167.55,lag=.1)
 f.add(1156.85,1167.55,word('m y n son pares',2.93,1.29,29,OCHRE,6,italic=True),d=.54)
 f.add(1157.27,1167.55,word('La fracción no era irreducible.',2.93,.51,30,INK,6.16),'rise',d=.64)
 f.stroke(1159,1167.55,line((.27,-.18),(5.59,-.18),FAINT,2.1),d=.7)
 f.add(1160.19,1167.55,eq(r'\frac{d}{s}=\sqrt{2}',2.93,-1.26,.89),d=.64)
 f.add(1162.71,1167.55,word('La raíz de dos es irracional.',2.93,-2.54,30,BLUE,6.13,italic=True),'rise',d=.67)
def run():
 f=Film(10);f.head();intro(f);supposition(f);odd(f);even(f);f.run()
if __name__=='__main__':run()
