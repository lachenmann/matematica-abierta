"""Datos propios del video: rótulos y condiciones."""
CAPS=[("¿Llenan la recta los racionales?","HUECOS"),("La diagonal del cuadrado","HUECOS"),("¿Dónde termina un conjunto?","DEFINICIÓN"),("Los racionales tienen huecos","ENUNCIADO"),
 ("Suponer que hay supremo","DEMOSTRACIÓN"),("Si el cuadrado es menor que dos","DEMOSTRACIÓN"),("Si el cuadrado es mayor que dos","DEMOSTRACIÓN"),("Un borde sin dueño","CIERRE")]
CABECERA="ANÁLISIS IN EXTENSO  /  VOL. I  /  TEOR. 3.23"
GLOSAS=set()
CONDICIONES=[r"no es vacío",r"está acotado",r"no tiene supremo en $\mathbb Q$"]
SUBS=[("entre ese al cuadrado","entre s al cuadrado"),("tres punto veintitrés","3.23"),("tres punto veintiuno","3.21"),("tres punto veinte","3.20"),("hache","h"),("equis","x"),(r"\bce\b","c"),("dos ese más uno","2s + 1"),("por dos ese","por 2s"),
 (r"(?<!entre )(?<!en )(?<!serio )\bese\b","s"),(r"\bs más h\b","s + h"),(r"\bs menos h\b","s − h"),("Definición 3","Definición 3")]
SILENCIOS=(2.4,.6,.75,1.4)     # entrada, entre frases, tras una frase corta, entre bloques
PAUSAS={("s01",2):2.0,("s04",0):1.0,("s08",1):.9,("s12",2):2.6,("s14",1):1.0}
