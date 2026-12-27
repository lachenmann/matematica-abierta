from pentagono import *
f=Film(11)
f.head();opening(f);geometry(f)
if 'semejantes' in globals():semejantes(f)
if 'resta' in globals():resta(f)
if 'descenso' in globals():descenso(f)
f.run()
