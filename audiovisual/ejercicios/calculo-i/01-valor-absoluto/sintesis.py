from pizarra import *


class P14(Pizarra):
    def construct(self):
        self.abrir("Dos usos del valor absoluto")
        self.voz("a")
        s = izq(nota("01", 23, MENTA), -6.16, 1.42)
        a = izq(
            txt("Comparar cuadrados o imponer dos condiciones", 28, PAPEL, weight=MEDIUM), -4.94, 1.42
        )
        f = pos(
            mat(
                r"\left|\frac{x^2-4x+3}{x^2+4x}\right|<1",
                r"\quad\Longleftrightarrow\quad",
                r"x\in\left(\frac38,+\infty\right)",
                f=45,
                cols={1: EJE, 2: MENTA},
            ),
            0,
            0.23,
        )
        self.en(0.11)
        self.play(entra(s), entra(a), run_time=0.68)
        self.en(0.25)
        self.play(Write(f[0]), run_time=1.5)
        self.en(0.55)
        self.play(Write(f[1:]), run_time=1.43)
        self.voz("b")
        b = izq(nota("02", 23, ORO), -6.16, -1.14)
        t = izq(txt("Comparar distancias en la recta", 28, PAPEL, weight=MEDIUM), -4.94, -1.14)
        g = pos(enunciado(43), -2.21, -2.24)
        m = pos(txt("Igualdad solo en", 24, GRIS), 2.33, -2.24)
        eq = mat("x=2", f=39, c=ORO).next_to(m, RIGHT, 0.18)
        self.play(Create(regla(-6.37, 6.37, -0.59)), entra(b), entra(t), run_time=0.75)
        self.en(0.19)
        self.play(Write(g), run_time=1.73)
        self.en(0.70)
        self.play(entra(m), Write(eq), run_time=0.85)
        self.en(0.85)
        self.play(Create(sub(g[0], MENTA)), Create(sub(g[4], ORO)), run_time=0.78)
        self.cerrar(2.90)
