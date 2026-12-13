"""Ejercicio 1. Conservar el dominio al simplificar una fracción algebraica."""

from pizarra import *


def condicion():
    return pos(mat(r"x\ne -2,\quad x\ne 2", f=33, c=ROSA), 4.83, 2.47)


def reducido():
    return mat(r"\left|\frac{x-3}{x-2}\right|", r"\le", "2", f=61, cols={1: MENTA})


def cuadrados():
    return mat(r"(x-3)^2", r"\le", r"4(x-2)^2", f=52, cols={0: AZUL, 2: ORO})


def producto():
    return pos(mat("(x-1)", "(3x-7)", r"\ge", "0", f=48, cols={0: AZUL, 1: ORO}), 0, 1.49)


class P02(Pizarra):
    def construct(self):
        self.abrir("El factor que desaparece")
        self.voz("a")
        q = pos(
            mat(r"\left|\frac{x^2-x-6}{x^2-4}\right|", r"\le", "2", f=63, cols={1: MENTA}),
            -3.55,
            0.75,
        )
        # Las barras extensibles se componen de varios glifos.
        num, den = q[0][4:10], q[0][11:15]
        self.play(Write(q), run_time=1.35)
        self.en(0.34)
        linea = sub(den, ORO)
        self.play(Create(linea), den.animate.set_color(ORO), run_time=0.66)
        cero = pos(mat("x^2-4", "=0", f=48, cols={0: ORO}), 2.87, 0.78)
        self.en(0.62)
        self.play(TransformFromCopy(den, cero[0]), Write(cero[1]), run_time=0.89)

        self.voz("b", 1.05)
        fac = pos(mat("(x-2)", "(x+2)", "=0", f=47, cols={0: ORO, 1: ORO}), 2.87, 0.78)
        self.play(ReplacementTransform(cero, fac), run_time=1.1)
        dos = pos(mat(r"x\ne 2", f=40, c=ROSA), fac[0].get_x(), -0.27)
        menos = pos(mat(r"x\ne-2", f=40, c=ROSA), fac[1].get_x(), -0.27)
        self.en(0.41)
        rayas = VGroup(sub(fac[0], ROSA), sub(fac[1], ROSA))
        self.play(Create(rayas[0]), entra(dos), run_time=0.8)
        self.en(0.7)
        self.play(Create(rayas[1]), entra(menos), run_time=0.8)

        self.voz("c")
        aviso = condicion()
        self.play(
            FadeOut(dos, menos, rayas, fac, linea),
            entra(aviso),
            den.animate.set_color(PAPEL),
            run_time=0.67,
        )
        self.play(num.animate.set_color(AZUL), run_time=0.57)
        suma = pos(mat(r"x^2-x-6", "=", "(x+m)", "(x+n)", f=40, cols={0: AZUL}), 2.70, 0.78)
        self.play(Write(suma), run_time=1.12)
        conds = pos(mat(r"mn=-6", r"\qquad", r"m+n=-1", f=39, c=GRIS), 2.70, -0.36)
        self.en(0.47)
        self.play(Write(conds[0]), run_time=0.73)
        self.en(0.73)
        self.play(Write(conds[2]), run_time=0.81)

        # Volver a multiplicar permite reconstruir las condiciones sobre m y n.
        self.voz("f")
        self.rastro(conds, ORO, 1.15)
        hilo = regla(-6.04, 6.04, -1.03, TRAZO)
        consejo = izq(nota("PARA REPASAR", 20, ORO), -5.89, -1.54)
        tema = izq(txt("Factorización de trinomios", 26, PAPEL, weight=MEDIUM), -5.89, -2.18)
        self.en(.45)
        self.play(Create(hilo), entra(consejo), run_time=.60)
        self.play(entra(tema), run_time=.62)

        self.voz("g")
        expansion = pos(mat(
            r"(x+m)(x+n)", "=", "x^2+", "(m+n)", "x+", "mn",
            f=38, cols={3: MENTA, 5: AZUL}), 2.59, -1.90)
        self.play(TransformFromCopy(suma[2:], expansion[0]), run_time=1.12)
        self.en(.22)
        self.play(Write(expansion[1:]), run_time=1.57)
        self.en(.51)
        self.play(conds[2].animate.set_color(MENTA), conds[0].animate.set_color(AZUL),
                  run_time=.72)
        self.en(.69)
        self.rastro(conds, MENTA, .90)
        self.hasta(self.fin + 2.85)
        self.play(FadeOut(hilo, consejo, tema, expansion), run_time=.54)

        self.voz("d")
        sol = pos(mat("m=-3", r"\qquad", "n=2", f=42, c=AZUL), 2.70, -1.44)
        self.play(Write(sol), run_time=1.04)
        completa = pos(
            mat(r"\left|\frac{(x-3)(x+2)}{(x-2)(x+2)}\right|", r"\le", "2", f=54, cols={1: MENTA}),
            -3.49,
            0.37,
        )
        # Cada factor entre paréntesis consta de cinco glifos.
        comun = VGroup(completa[0][9:14], completa[0][20:25])
        comun.set_color(ORO)
        self.play(ReplacementTransform(q, completa), FadeOut(suma, conds, sol), run_time=0.86)
        justificativo = pos(mat(r"x+2\ne 0", f=38, c=ORO), -3.49, -1.36)
        cruces = VGroup(*(tachar(z, ROSA) for z in comun))
        self.en(0.4)
        self.play(Create(cruces), run_time=0.66)
        paso = pos(mat(r"\Longleftrightarrow", f=39, c=EJE), 0.35, 0.37)
        simple = pos(reducido(), 3.47, 0.37)
        self.play(FadeIn(paso), TransformFromCopy(completa, simple), run_time=1.04)
        self.en(0.73)
        self.play(entra(justificativo), run_time=0.56)

        self.voz("e")
        self.play(FadeOut(cruces, justificativo, paso), run_time=0.38)
        prueba = pos(mat(r"x=-2", f=41, c=ROSA), 0, 1.55)
        valor = pos(
            mat(r"\left|\frac{-5}{-4}\right|", "=", r"\frac54", f=46, cols={2: MENTA}), 3.47, -1.40
        )
        self.play(entra(prueba), Write(valor), run_time=1.15)
        self.en(0.5)
        indef = pos(mat(r"\frac00", f=47, c=ROSA), -4.71, -1.40)
        leyenda = txt("sin definir", 25, ROSA).next_to(indef, RIGHT, 0.31)
        self.play(Write(indef), entra(leyenda), run_time=1.05)
        self.en(0.76)
        self.rastro(aviso, ROSA, 0.9)
        self.cerrar()


class P03(Pizarra):
    def construct(self):
        self.abrir("Cómo quitar el denominador")
        self.add(condicion())
        self.voz("a")
        inicial = pos(reducido(), -3.48, 0.65)
        self.play(Write(inicial), run_time=1.12)
        signo1 = pos(
            mat("x<2", r"\ \Rightarrow\ ", "x-2<0", f=39, cols={1: EJE, 2: ROSA}), 2.99, 1.17
        )
        signo2 = pos(
            mat("x>2", r"\ \Rightarrow\ ", "x-2>0", f=39, cols={1: EJE, 2: MENTA}), 2.99, 0.12
        )
        self.play(Write(signo1), run_time=1.06)
        self.en(0.49)
        self.play(Write(signo2), run_time=0.97)
        pregunta = pos(txt("¿Podemos evitar la separación en casos?", 28, GRIS), 0, -1.48)
        self.en(0.75)
        self.play(entra(pregunta), run_time=0.54)

        self.voz("b", 1.01)
        segunda = pos(mat(r"\frac{|x-3|}{|x-2|}", r"\le", "2", f=60, cols={1: MENTA}), 3.48, 0.65)
        segunda[0][-5:].set_color(ORO)
        ley = pos(
            mat(
                r"\left|\frac ab\right|",
                "=",
                r"\frac{|a|}{|b|}",
                r"\qquad b\ne 0",
                f=42,
                cols={3: GRIS},
            ),
            0,
            -1.46,
        )
        self.play(FadeOut(signo1, signo2, pregunta), run_time=0.54)
        self.play(Write(ley), run_time=1.54)
        paso = pos(mat(r"\Longleftrightarrow", f=39, c=EJE), 0, 0.65)
        self.en(0.49)
        self.play(entra(paso), TransformFromCopy(inicial, segunda), run_time=1.35)

        self.voz("c")
        positivo = pos(
            mat(
                r"x\ne2", r"\quad\Rightarrow\quad", r"|x-2|>0", f=41, cols={0: ROSA, 1: EJE, 2: ORO}
            ),
            0,
            -1.15,
        )
        self.play(FadeOut(ley, inicial, paso), segunda.animate.set_x(0), run_time=0.65)
        self.play(Write(positivo), run_time=1.08)
        por = pos(
            mat(
                r"\frac{|x-3|}{|x-2|}",
                r"\cdot",
                r"|x-2|",
                r"\le",
                "2",
                r"\cdot",
                r"|x-2|",
                f=51,
                cols={2: ORO, 3: MENTA, 6: ORO},
            ),
            0,
            0.65,
        )
        por[0][-5:].set_color(ORO)
        self.en(0.42)
        self.play(ReplacementTransform(segunda, por), run_time=0.93)
        cortes = VGroup(tachar(por[0][-5:]), tachar(por[2]))
        self.play(Create(cortes), run_time=0.52)
        desigualdad = pos(
            mat("|x-3|", r"\le", "2|x-2|", f=54, cols={0: AZUL, 1: MENTA, 2: ORO}), 0, 1.16
        )
        self.en(0.73)
        self.play(FadeOut(cortes, positivo), ReplacementTransform(por, desigualdad), run_time=0.99)

        self.voz("d")
        no_neg = VGroup(
            *(Brace(z, DOWN, buff=0.10, color=GRIS) for z in (desigualdad[0], desigualdad[2]))
        )
        valores = VGroup(*(mat(r"\ge 0", f=32, c=GRIS).next_to(b, DOWN, buff=0.10) for b in no_neg))
        self.play(Create(no_neg), FadeIn(valores), run_time=0.98)
        self.en(0.38)
        cuadrado = pos(cuadrados(), 0, -1.33)
        enlace = pos(mat(r"\Updownarrow", f=36, c=MENTA), 0, -0.16)
        self.play(FadeOut(no_neg, valores), Write(enlace), run_time=0.63)
        self.play(TransformFromCopy(desigualdad, cuadrado), run_time=1.08)
        self.en(0.76)
        self.play(Create(foco(cuadrado)), run_time=0.60)
        self.cerrar()


def punto(t):
    return coord(1.5 * t - 0.2, -0.59)


def base_signos():
    """La recta al final de P04 se conserva al comenzar P05."""
    eje = ejes(-4.42, 6.23, -0.59)
    marcas = VGroup(*(raya(punto(t), 0.13) for t in (1, 7 / 3)))
    etiquetas = VGroup(
        pos(mat("1", f=36), punto(1)[0], -1.02),
        pos(mat(r"\frac73", f=39), punto(7 / 3)[0], -1.14),
    )
    divisiones = VGroup(
        *(
            DashedLine(
                punto(t) + UP * 0.17,
                punto(t) + UP * 1.52,
                dash_length=0.073,
                stroke_width=2.0,
                color=EJE,
            )
            for t in (1, 7 / 3)
        )
    )
    return VGroup(eje, marcas, etiquetas, divisiones)


class P04(Pizarra):
    def construct(self):
        self.abrir("Una diferencia de cuadrados")
        aviso = condicion()
        self.add(aviso)
        self.voz("a")
        antes = pos(cuadrados(), 0, 1.36)
        self.play(entra(antes), run_time=0.55)
        dif = pos(
            mat(r"[2(x-2)]^2", "-", r"(x-3)^2", r"\ge", "0", f=48, cols={0: ORO, 2: AZUL}), 0, -0.02
        )
        self.en(0.16)
        self.play(TransformFromCopy(antes, dif), run_time=1.25)
        ident = pos(mat("a^2-b^2", "=", "(a-b)", "(a+b)", f=45, c=GRIS), 0, -1.64)
        self.en(0.68)
        self.play(Write(ident[:2]), run_time=0.93)

        self.voz("b", 1.04)
        self.play(Write(ident[2:]), run_time=1.14)
        self.play(FadeOut(antes), dif.animate.set_y(1.44), run_time=0.81)
        par = pos(
            mat(
                r"[2(x-2)",
                "-",
                r"(x-3)]",
                r"[2(x-2)",
                "+",
                r"(x-3)]",
                r"\ge",
                "0",
                f=43,
                cols={1: ROSA, 4: MENTA},
            ),
            0,
            0.05,
        )
        self.en(0.37)
        self.play(TransformFromCopy(ident[2], par[:3]), run_time=1.07)
        self.en(0.68)
        self.play(TransformFromCopy(ident[3], par[3:6]), Write(par[6:]), run_time=1.15)

        self.voz("c")
        self.play(FadeOut(dif, ident), par.animate.set_y(1.43), run_time=0.72)
        self.resaltar(par[1], ROSA)
        izquierda = pos(mat("2x-4", "-x", "+3", f=47, cols={1: ROSA, 2: ROSA}), -3.22, -0.05)
        derecha = pos(mat("2x-4", "+x", "-3", f=47), 3.22, -0.05)
        self.en(0.42)
        self.play(TransformFromCopy(par[:3], izquierda[:2]), run_time=0.98)
        self.en(0.70)
        self.play(Write(izquierda[2]), Create(sub(izquierda[2], ROSA)), run_time=0.73)

        self.voz("d")
        uno = pos(mat("x-1", f=51, c=AZUL), -3.22, -1.33)
        otro = pos(mat("3x-7", f=51, c=ORO), 3.22, -1.33)
        self.play(TransformFromCopy(izquierda, uno), run_time=1.15)
        self.en(0.46)
        self.play(TransformFromCopy(par[3:6], derecha), run_time=0.99)
        self.en(0.69)
        self.play(TransformFromCopy(derecha, otro), run_time=1.04)

        self.voz("e")
        p = producto()
        base = base_signos()
        restos = [
            obj for obj in self.mobjects if obj not in self.fijos + [self.titulo, aviso, uno, otro]
        ]
        # No arrastrar el aviso del dominio entre los dos factores.
        self.play(
            FadeOut(Group(*restos)), ReplacementTransform(VGroup(uno, otro), p), run_time=0.88
        )
        r1 = pos(mat("x-1=0", r"\ \Rightarrow\ ", "x=1", f=35, cols={2: AZUL, 1: EJE}), -2.56, 0.28)
        r2 = pos(
            mat("3x-7=0", r"\ \Rightarrow\ ", r"x=\frac73", f=35, cols={2: ORO, 1: EJE}), 3.27, 0.28
        )
        self.en(0.18)
        self.play(Write(r1), run_time=0.87)
        self.en(0.35)
        self.play(Write(r2), run_time=0.98)
        self.en(0.56)
        self.play(
            Create(base[0]),
            FadeIn(base[1]),
            TransformFromCopy(r1[2], base[2][0]),
            TransformFromCopy(r2[2], base[2][1]),
            run_time=1.12,
        )
        self.en(0.78)
        self.play(FadeOut(r1, r2), Create(base[3]), run_time=0.71)
        self.cerrar()


def columna(x, arriba, abajo):
    return VGroup(pos(mat(arriba, f=43, c=AZUL), x, 0.65), pos(mat(abajo, f=43, c=ORO), x, -0.04))


class P05(Pizarra):
    def construct(self):
        self.abrir("Tres intervalos")
        aviso = condicion()
        p = producto()
        base = base_signos()
        self.add(aviso, p, base)
        self.voz("a")
        etiquetas = VGroup(
            pos(mat("x-1", f=32, c=AZUL), -5.38, 0.65), pos(mat("3x-7", f=32, c=ORO), -5.38, -0.04)
        )
        iz = columna(-1.52, "-", "-")
        ce = columna(2.30, "+", "-")
        der = columna(4.73, "+", "+")
        extremo_i = Arrow(
            punto(1), coord(-4.43, -0.59), buff=0, color=MENTA, stroke_width=7, tip_length=0.18
        )
        extremo_d = Arrow(
            punto(7 / 3), coord(6.23, -0.59), buff=0, color=MENTA, stroke_width=7, tip_length=0.18
        )
        self.play(entra(etiquetas), run_time=0.55)
        self.en(0.14)
        self.play(Write(iz), run_time=0.81)
        self.en(0.32)
        self.play(GrowArrow(extremo_i), run_time=0.82)
        self.en(0.55)
        self.play(Write(der), run_time=0.81)
        self.en(0.77)
        self.play(GrowArrow(extremo_d), run_time=0.81)

        self.voz("b")
        medio = regla(punto(1)[0] + 0.06, punto(7 / 3)[0] - 0.06, -0.59, ROSA, 5)
        self.play(Write(ce), run_time=0.96)
        self.en(0.21)
        self.play(Create(medio), run_time=0.68)
        descartar = pos(
            mat(
                r"1<x<\frac73",
                r"\quad\Rightarrow\quad",
                r"(x-1)(3x-7)<0",
                f=40,
                cols={1: EJE, 2: ROSA},
            ),
            0,
            -2.11,
        )
        self.en(0.39)
        self.play(Write(descartar), run_time=1.39)
        dos = VGroup(raya(punto(2), 0.095, ROSA), pos(mat("2", f=32, c=ROSA), punto(2)[0], -1.02))
        self.en(0.78)
        self.play(FadeIn(dos), FadeOut(medio), run_time=0.60)

        self.voz("c")
        self.play(FadeOut(iz, ce, der, etiquetas, base[3], dos, descartar), run_time=0.45)
        t1 = pos(
            mat(
                "x=1", r"\quad", r"\left|\frac{-2}{-1}\right|", "=2", f=42, cols={0: AZUL, 3: MENTA}
            ),
            -3.15,
            0.35,
        )
        t2 = pos(
            mat(
                r"x=\frac73",
                r"\quad",
                r"\left|\frac{-2/3}{1/3}\right|",
                "=2",
                f=42,
                cols={0: ORO, 3: MENTA},
            ),
            3.15,
            0.35,
        )
        self.play(Write(t1[:3]), Write(t2[:3]), run_time=1.36)
        self.en(0.43)
        self.play(Write(t1[3]), Write(t2[3]), run_time=0.73)
        puntos = VGroup(*(Dot(punto(t), radius=0.111, color=MENTA) for t in (1, 7 / 3)))
        self.en(0.7)
        self.play(LaggedStart(*(GrowFromCenter(z) for z in puntos), lag_ratio=0.44), run_time=0.86)

        self.voz("d")
        huella = pos(mat("-2", f=36, c=ROSA), punto(-2)[0], -1.02)
        senal = pos(mat(r"x=-2", f=39, c=ROSA), -4.81, 0.32)
        self.play(FadeOut(t1, t2), entra(huella), Write(senal), run_time=0.83)
        prueba = pos(
            mat(r"(-3)(-13)", "=", "39", r"\ge 0", f=41, cols={2: MENTA, 3: MENTA}), -0.43, 0.32
        )
        self.en(0.31)
        self.play(Write(prueba), run_time=1.26)
        fuera = pos(mat(r"(-2)^2-4=0", f=39, c=ROSA), 4.53, 0.32)
        hueco = anillo(punto(-2), ROSA, 0.135)
        self.en(0.67)
        self.play(entra(fuera), FadeIn(hueco), run_time=0.77)

        self.voz("e")
        recta = VGroup(base[0], base[1], base[2], extremo_i, extremo_d, puntos, huella, hueco)
        self.play(
            FadeOut(senal, prueba, fuera),
            recta.animate.shift(UP * 0.65 + LEFT * 0.90),
            run_time=0.69,
        )
        self.rastro(huella, ROSA, 0.82)
        uno, dos, tres = r"(-\infty,-2)", r"(-2,1]", r"\left[\frac73,+\infty\right)"
        solucion = pos(mat("S=", uno, r"\cup", dos, r"\cup", tres, f=49, c=MENTA), 0, -1.93)
        self.en(0.26)
        self.play(Write(solucion[1]), run_time=0.91)
        self.en(0.47)
        self.play(Write(solucion[2:4]), run_time=0.94)
        self.en(0.69)
        self.play(Write(solucion[4:]), run_time=0.89)
        self.play(Write(solucion[0]), Create(foco(solucion)), run_time=0.69)
        self.cerrar(1.79)
