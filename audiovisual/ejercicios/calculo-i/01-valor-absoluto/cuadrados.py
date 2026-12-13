from pizarra import *


class P03(Pizarra):
    def construct(self):
        self.abrir("Multiplicar sin cambiar el sentido")
        self.voz("a")
        a = pos(mat(r"A=x^2-4x+3", f=40, c=AZUL), -3.13, 1.55)
        b = pos(mat(r"B=x^2+4x", f=40, c=ORO), 3.15, 1.55)
        self.en(0.19)
        self.play(Write(a), run_time=1.39)
        self.en(0.63)
        self.play(Write(b), run_time=1.11)
        self.voz("b")
        paso = pos(mat(r"\left|\frac{A}{B}\right|", "<", "1", f=54), -3.11, 0.18)
        sig = pos(mat(r"\iff", f=44, c=EJE), 0, 0.18)
        ratio = pos(mat(r"\frac{|A|}{|B|}", "<", "1", f=54), 3.15, 0.18)
        self.play(Write(paso), run_time=0.91)
        self.en(0.37)
        self.play(FadeIn(sig), TransformFromCopy(paso, ratio), run_time=1.36)
        self.voz("c")
        posb = pos(mat(r"B\ne 0", r"\ \Longrightarrow\ ", r"|B|>0", f=40, c=ORO), 0, -1.40)
        self.play(Write(posb[0]), run_time=0.74)
        self.en(0.40)
        self.play(Write(posb[1:]), run_time=1.22)
        self.en(0.76)
        self.rastro(posb[2], ORO, 1.0)
        self.voz("d")
        exp = pos(
            mat(
                r"\frac{|A|}{|B|}",
                r"\cdot",
                r"|B|",
                "<",
                "1",
                r"\cdot",
                r"|B|",
                f=55,
                cols={2: ORO, 6: ORO},
            ),
            0,
            0.08,
        )
        self.play(
            FadeOut(paso),
            FadeOut(sig),
            ReplacementTransform(ratio, exp),
            posb.animate.move_to(coord(0, -2.34)),
            run_time=1.13,
        )
        self.en(0.31)
        self.play(Create(sub(exp[2], ORO)), Create(sub(exp[6], ORO)), run_time=0.67)
        self.en(0.45)
        t1 = tachar(VGroup(*exp[0][-3:]))
        t2 = tachar(exp[2])
        self.play(Create(t1), Create(t2), run_time=0.64)
        red = pos(mat(r"|A|", "<", r"|B|", f=56, cols={0: AZUL, 2: ORO}), 0, -1.35)
        self.en(0.68)
        self.play(Write(red), run_time=1.1)
        self.voz("e")
        resto = [m for m in self.mobjects if m not in self.fijos + [self.titulo, a, b, red]]
        self.play(FadeOut(Group(*resto)), red.animate.move_to(coord(0, 0.36)), run_time=0.88)
        cond = pos(mat(r"|A|\ge0", r"\qquad", r"|B|\ge0", f=38, c=GRIS), 0, -0.64)
        self.en(0.20)
        self.play(entra(cond), run_time=0.69)
        pie = pos(
            txt("Elevar al cuadrado conserva el orden en los reales no negativos.", 26, MENTA), 0, -2.53
        )
        self.en(0.55)
        self.play(entra(pie), run_time=0.67)
        self.voz("f")
        square = pos(mat("A^2", "<", "B^2", f=61, cols={0: AZUL, 2: ORO}), 0, -1.19)
        self.play(FadeOut(cond), run_time=0.47)
        self.play(TransformFromCopy(red, square), run_time=1.32)
        flecha = pos(mat(r"\Updownarrow", f=33, c=MENTA), 0, -0.44)
        self.en(0.56)
        self.play(Write(flecha), Create(foco(square, MENTA, 0.12)), run_time=0.89)
        self.cerrar()


class P04(Pizarra):
    def construct(self):
        self.abrir("Una diferencia de cuadrados")
        self.voz("a")
        ini = pos(mat(r"A^2", "<", r"B^2", f=59, cols={0: AZUL, 2: ORO}), 0, 1.30)
        self.play(Write(ini), run_time=1.11)
        exp = pos(mat(r"(x^2-4x+3)^2", "<", r"(x^2+4x)^2", f=47, cols={0: AZUL, 2: ORO}), 0, -0.33)
        self.en(0.23)
        self.play(TransformFromCopy(ini, exp), run_time=1.37)
        self.en(0.68)
        self.play(FadeOut(exp), run_time=0.72)
        self.voz("b")
        resta = pos(mat(r"A^2", r"-A^2", "<", r"B^2", r"-A^2", f=54, cols={1: AZUL, 4: AZUL}), 0, 0.01)
        self.play(Write(resta), run_time=1.6)
        cero = pos(mat("0", "<", r"B^2-A^2", f=51), 0, 0.01)
        self.en(0.32)
        self.play(ReplacementTransform(resta, cero), run_time=0.89)
        dif = pos(mat(r"B^2-A^2", ">", "0", f=53), 0, 0.01)
        self.en(0.52)
        self.play(TransformMatchingTex(cero, dif, path_arc=0.45), run_time=1.05)
        self.en(0.83)
        self.play(Create(sub(dif[0], MENTA)), run_time=0.55)
        self.voz("c")
        prod = pos(mat(r"(B-A)", r"(B+A)", ">", "0", f=58, cols={0: MENTA, 1: ORO}), 0, -1.54)
        self.en(0.18)
        self.play(Write(prod[0]), run_time=0.83)
        self.en(0.40)
        self.play(Write(prod[1:]), run_time=1.06)
        lab1 = txt("diferencia", 23, MENTA).next_to(prod[0], DOWN, 0.31)
        lab2 = txt("suma", 23, ORO).next_to(prod[1], DOWN, 0.31)
        self.en(0.63)
        self.play(entra(lab1), entra(lab2), run_time=0.62)
        self.cerrar()


def igual(m, idx, x, y):
    pos(m, 0, y)
    return m.shift((x - m[idx].get_x()) * RIGHT)


class P05(Pizarra):
    def construct(self):
        self.abrir("Calculemos los dos factores")
        self.voz("a")
        a = igual(
            mat("B-A", "=", r"(x^2+4x)", "-", r"(x^2-4x+3)", f=46, cols={0: MENTA, 3: ROSA}),
            1,
            -2.54,
            1.32,
        )
        self.play(Write(a[:2]), run_time=0.84)
        self.en(0.30)
        self.play(Write(a[2]), run_time=0.87)
        self.en(0.59)
        self.play(Write(a[3:]), run_time=1.01)
        self.voz("b")
        self.resaltar(a[3], ROSA)
        b = igual(
            mat(
                "=",
                r"x^2",
                "+",
                "4x",
                "-",
                r"x^2",
                "+",
                "4x",
                "-",
                "3",
                f=46,
                cols={4: ROSA, 6: ROSA, 8: ROSA},
            ),
            0,
            -2.54,
            0.23,
        )
        self.en(0.32)
        self.play(Write(b[:4]), run_time=0.9)
        self.en(0.52)
        self.play(LaggedStart(*[Write(b[i : i + 2]) for i in (4, 6, 8)], lag_ratio=0.63), run_time=1.97)
        self.voz("c")
        cortes = VGroup(tachar(b[1]), tachar(b[4:6]))
        self.play(Create(cortes), run_time=0.82)
        self.en(0.29)
        rayas = VGroup(sub(b[3]), sub(b[7]))
        self.play(Create(rayas), run_time=0.68)
        c = igual(mat("=", "8x", "-3", f=52, cols={1: MENTA, 2: MENTA}), 0, -2.54, -0.96)
        self.en(0.56)
        self.play(Write(c[:2]), run_time=0.69)
        self.en(0.82)
        self.play(Write(c[2]), run_time=0.5)
        self.voz("d", 0.95)
        r = pos(mat("B-A", "=", "8x-3", f=41, c=MENTA), -3.24, -2.43)
        self.play(FadeOut(a, b, c, cortes, rayas), entra(r), run_time=0.76)
        u = igual(mat("B+A", "=", r"(x^2+4x)", "+", r"(x^2-4x+3)", f=46, cols={0: ORO}), 1, -2.54, 1.32)
        v = igual(mat("=", r"x^2", "+", "4x", "+", r"x^2", "-", "4x", "+", "3", f=46), 0, -2.54, 0.23)
        self.play(Write(u), run_time=1.75)
        self.en(0.56)
        self.play(Write(v), run_time=1.73)
        self.voz("e")
        s1 = VGroup(tachar(v[2:4]), tachar(v[6:8]))
        s2 = VGroup(sub(v[1], ORO), sub(v[5], ORO))
        self.en(0.12)
        self.play(Create(s1), run_time=0.88)
        self.en(0.39)
        self.play(Create(s2), run_time=0.62)
        w = igual(mat("=", r"2x^2", "+3", f=52, cols={1: ORO, 2: ORO}), 0, -2.54, -0.96)
        self.en(0.55)
        self.play(Write(w[:2]), run_time=0.72)
        self.en(0.79)
        self.play(Write(w[2]), run_time=0.53)
        self.voz("f", 0.85)
        t = pos(mat("B+A", "=", r"2x^2+3", f=41, c=ORO), 3.24, 1.28)
        self.play(FadeOut(u, v, w, s1, s2), r.animate.set_y(1.28), entra(t), run_time=0.86)
        p = pos(factor(60), 0, -0.20)
        self.play(TransformFromCopy(VGroup(r, t), p), run_time=1.26)
        q = pos(txt("¿Qué factor puede cambiar de signo?", 31, GRIS), 0, -1.87)
        self.en(0.56)
        self.play(entra(q), run_time=0.64)
        self.cerrar(1.68)


class P06(Pizarra):
    def construct(self):
        self.abrir("El signo del producto")
        self.voz("a")
        p = pos(factor(54), 0, 1.30)
        self.play(entra(p), run_time=0.52)
        tr = sub(p[1], ORO)
        self.play(Create(tr), run_time=0.52)
        cadena = pos(
            mat(
                "x^2",
                r"\ge",
                "0",
                r"\quad\Longrightarrow\quad",
                r"2x^2+3",
                r"\ge",
                "3",
                ">",
                "0",
                f=44,
                cols={3: EJE, 4: ORO, 5: ORO, 6: ORO, 7: ORO, 8: ORO},
            ),
            0,
            -0.08,
        )
        self.voz("b")
        self.play(Write(cadena[0]), run_time=0.62)
        self.en(0.20)
        self.play(Write(cadena[1:3]), run_time=0.95)
        self.en(0.465)
        self.play(Write(cadena[3:5]), run_time=1.55)
        self.en(0.77)
        self.play(Write(cadena[5:7]), run_time=0.75)
        self.en(0.91)
        self.play(Write(cadena[7:]), ShowPassingFlash(foco(p[1], ORO), time_width=1.2), run_time=1.05)
        self.voz("c")
        quitar = pos(mat(r"\frac{(8x-3)(2x^2+3)}{2x^2+3}", ">", r"\frac{0}{2x^2+3}", f=47), 0, -1.83)
        self.play(Write(quitar), run_time=1.64)
        self.en(0.31)
        self.play(Indicate(quitar[1], color=MENTA, scale_factor=1.24), run_time=1.02)
        a = pos(mat("8x-3", ">", "0", f=51, c=MENTA), 0, -0.22)
        self.en(0.55)
        self.play(
            FadeOut(quitar), FadeOut(cadena), FadeOut(tr), ReplacementTransform(p, a), run_time=0.85
        )
        self.play(a.animate.set_y(1.32), run_time=0.72)
        self.voz("d")
        b = pos(mat("8x", ">", "3", f=50), 0, 0.15)
        mas = izq(mat(r"+\,3", f=36, c=GRIS), 2.54, 0.73)
        dividido = izq(mat(r"\div\,8", f=36, c=GRIS), 2.54, -0.59)
        self.play(entra(mas), TransformFromCopy(a, b), run_time=1.24)
        self.en(0.47)
        c = pos(mat(r"\frac{8x}{8}", ">", r"\frac{3}{8}", f=50), 0, -1.53)
        self.play(entra(dividido), Write(c), run_time=1.35)
        self.voz("e")
        d = pos(mat("x", ">", r"\frac{3}{8}", f=57, c=MENTA), 0, -1.50)
        self.play(ReplacementTransform(c, d), run_time=0.98)
        self.en(0.52)
        self.play(Create(foco(d)), run_time=0.62)
        self.cerrar(1.10)


class P07(Pizarra):
    def construct(self):
        self.abrir("El conjunto solución")
        self.voz("a")
        h = 0.30

        def x(t):
            return coord(1.56 + 1.60 * t, h)

        eje = ejes(-6.22, 6.22, h)
        ticks = VGroup(*[raya(x(t)) for t in [-4, -3, -2, -1, 0, 1, 2]])
        labels = VGroup(*[pos(mat(str(t), f=29, c=GRIS), x(t)[0], h - 0.41) for t in [-4, 0, 1, 2]])
        lim = pos(mat(r"\frac38", f=38, c=ORO), x(0.375)[0], h + 0.60)
        self.play(Create(eje), FadeIn(ticks), FadeIn(labels), run_time=0.99)
        tmp = DashedLine(
            x(0.375) + UP * 0.24, x(0.375) - UP * 0.24, dash_length=0.08, stroke_width=3, color=ORO
        )
        self.play(Write(lim), Create(tmp), run_time=0.76)
        preg = pos(txt("¿Se incluye el extremo?", 29, ORO), 0, -1.71)
        self.en(0.65)
        self.play(entra(preg), run_time=0.54)
        self.voz("b", 1.02)
        exp = pos(
            mat(
                r"8\cdot\frac38-3",
                "=",
                "0",
                r"\ \Longrightarrow\ ",
                "B-A=0",
                r"\ \Longrightarrow\ ",
                "A=B",
                f=42,
                cols={3: EJE, 5: EJE, 6: ORO},
            ),
            0,
            -1.41,
        )
        self.play(FadeOut(preg), Write(exp[:3]), run_time=1.43)
        self.en(0.45)
        self.play(Write(exp[3:5]), run_time=1.1)
        self.en(0.72)
        self.play(Write(exp[5:]), run_time=0.94)
        self.voz("c")
        razon = pos(
            mat(r"\left|\frac AB\right|", "=", "1", r"\ \not<\ ", "1", f=47, cols={3: ROSA}), 0, -1.52
        )
        self.play(ReplacementTransform(exp, razon), run_time=1.12)
        self.en(0.41)
        self.resaltar(razon[3], ROSA)
        an = anillo(x(0.375))
        self.en(0.73)
        self.play(FadeOut(tmp), Create(an), lim.animate.set_color(MENTA), run_time=0.71)
        self.voz("d")
        tramo = Arrow(
            x(0.375) + RIGHT * 0.12, coord(6.26, h), buff=0, stroke_width=7, color=MENTA, tip_length=0.21
        )
        self.play(FadeOut(razon), GrowArrow(tramo), run_time=1.38)
        self.en(0.41)
        out = VGroup(*[anillo(x(i), ROSA, 0.095) for i in [0, -4]])
        self.play(Create(out[0]), labels[1].animate.set_color(ROSA), run_time=0.52)
        self.en(0.60)
        self.play(Create(out[1]), labels[0].animate.set_color(ROSA), run_time=0.56)
        self.voz("e")
        res = pos(mat("S", "=", r"\left(\frac38,+\infty\right)", f=51, c=MENTA), 0, -1.65)
        self.play(Write(res), run_time=1.69)
        self.en(0.49)
        caja = foco(res)
        self.play(Create(caja), run_time=0.7)
        self.voz("f")
        self.play(VGroup(res, caja).animate.scale(0.83).move_to(coord(-3.46, -1.67)), run_time=0.84)
        marca = Dot(x(1), color=PAPEL, radius=0.089)
        pr = pos(
            mat(
                r"x=1",
                r"\quad\Longrightarrow\quad",
                r"\left|\frac{0}{5}\right|",
                "=",
                "0",
                "<",
                "1",
                f=39,
                cols={0: GRIS, 1: EJE, 5: MENTA, 6: MENTA},
            ),
            2.77,
            -1.67,
        )
        self.en(0.30)
        self.play(FadeIn(marca), Write(pr[:2]), run_time=1.02)
        self.en(0.52)
        self.play(Write(pr[2:5]), run_time=1.13)
        self.en(0.82)
        self.play(Write(pr[5:]), run_time=0.59)
        self.cerrar(1.19)
