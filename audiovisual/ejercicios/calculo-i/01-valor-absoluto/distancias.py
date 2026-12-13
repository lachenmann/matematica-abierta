from pizarra import *


class DecimalES(DecimalNumber):
    def _get_num_string(self, number):
        return super()._get_num_string(number).replace(".", ",")


class P11(Pizarra):
    def construct(self):
        self.abrir("Tres valores absolutos, tres distancias")
        self.voz("a")
        e = pos(enunciado(49), -0.92, 1.40)
        todo = mat(r"\quad (x\in\mathbb R)", f=36, c=GRIS).next_to(e, RIGHT, 0.47)
        self.en(0.17)
        self.play(Write(e[:5]), run_time=2.65)
        self.en(0.60)
        self.play(Write(e[5:]), run_time=0.85)
        self.en(0.80)
        self.play(entra(todo), run_time=0.61)
        self.voz("b")
        self.resaltar(e[6], ORO)
        self.en(0.43)
        h = -0.49

        def pt(v, y=h):
            return coord((v - 2.5) * 2.30, y)

        eje = ejes(-5.94, 5.94, h)
        puntos = VGroup(*[raya(pt(t)) for t in (1, 2, 3, 4)])
        ns = VGroup(*[mat(str(t), f=34, c=GRIS).move_to(pt(t, h - 0.39)) for t in (1, 2, 3, 4)])
        x = ValueTracker(1.5)

        def v():
            return x.get_value()

        def d1():
            return round(abs(v() - 1), 2)

        def d3():
            return round(abs(v() - 3), 2)

        def segmento(a, b, y, c):
            if abs(a - b) < 0.00001:
                b = a + 0.00001
            return Line(pt(a, y), pt(b, y), stroke_width=7, color=c)

        self.play(Create(eje), FadeIn(puntos), FadeIn(ns), run_time=1.03)
        self.play(e.animate.scale(0.89).move_to(coord(0, 1.65)), FadeOut(todo), run_time=0.90)
        self.voz("c")
        e[2].set_color(GRIS)
        marca = always_redraw(lambda: Dot(pt(v()), color=PAPEL, radius=0.084))
        vert = always_redraw(
            lambda: DashedLine(pt(v()), pt(v(), 0.68), dash_length=0.055, color=GRIS, stroke_width=1.8)
        )
        mov = mat("x", f=38).move_to(pt(v(), 0.94))
        mov.add_updater(lambda m: m.move_to(pt(v(), 0.94)))
        verde = always_redraw(lambda: segmento(1, v(), 0.49, MENTA))
        oro = always_redraw(lambda: segmento(v(), 3, 0.01, ORO))
        g1 = Line(pt(1), pt(1, 0.49), stroke_width=2.6, color=MENTA)
        g3 = Line(pt(3), pt(3, 0.01), stroke_width=2.6, color=ORO)
        self.play(FadeIn(marca), FadeIn(mov), FadeIn(vert), run_time=0.63)
        self.en(0.2)
        uv1, uv3 = sub(e[0], MENTA), sub(e[4], ORO)
        self.play(Create(g1), FadeIn(verde), Create(uv1), run_time=0.84)
        self.en(0.61)
        self.play(Create(g3), FadeIn(oro), Create(uv3), run_time=0.89)
        self.voz("d")
        corchete = VGroup(
            regla(pt(1)[0], pt(3)[0], -1.27, EJE, 2.7),
            raya(pt(1, -1.27), 0.085, EJE),
            raya(pt(3, -1.27), 0.085, EJE),
        )
        long = mat("2", f=31, c=GRIS).move_to(pt(2, -1.57))
        solo = pos(mat(r"|x-1|", "+", r"|x-3|", f=45, cols={0: MENTA, 2: ORO}), 0, 1.65)
        self.play(
            ReplacementTransform(e, solo),
            FadeOut(uv1, uv3),
            Create(corchete),
            FadeIn(long),
            run_time=0.98,
        )

        def numero(fn, xpos, col):
            a = DecimalES(
                fn(),
                num_decimal_places=2,
                font_size=47,
                color=col,
                group_with_commas=False,
                edge_to_fix=ORIGIN,
            )
            pos(a, xpos, -2.36)
            a.add_updater(lambda m: pos(m.set_value(fn()), xpos, -2.36))
            return a

        self.en(0.39)
        n1 = numero(d1, -2.28, MENTA)
        n3 = numero(d3, 0, ORO)
        nsum = numero(lambda: d1() + d3(), 2.28, PAPEL)
        mas = pos(mat("+", f=42), -1.14, -2.36)
        iguala = pos(mat("=", f=42), 1.14, -2.36)
        self.play(FadeIn(n1), FadeIn(mas), FadeIn(n3), run_time=0.73)
        self.en(0.76)
        self.play(FadeIn(iguala), FadeIn(nsum), run_time=0.7)
        self.voz("e")
        self.play(x.animate.set_value(2.68), run_time=2.32, rate_func=smooth)
        self.play(x.animate.set_value(1.72), run_time=1.82, rate_func=smooth)
        self.play(Create(foco(nsum, PAPEL, 0.12)), run_time=0.64)
        self.voz("f", 0.87)
        self.play(x.animate.set_value(4), run_time=2.40, rate_func=smooth)
        self.en(0.35)
        ida = Arrow(pt(1, 0.49), pt(4, 0.49), color=MENTA, stroke_width=6, tip_length=0.20, buff=0)
        vuelta = Arrow(pt(4, 0.01), pt(3, 0.01), color=ORO, stroke_width=6, tip_length=0.20, buff=0)
        self.play(GrowArrow(ida), run_time=1.49)
        self.en(0.69)
        self.play(GrowArrow(vuelta), run_time=1.24)
        self.voz("g")
        self.play(Indicate(VGroup(corchete, long), scale_factor=1.04, color=ORO), run_time=1.21)
        self.en(0.37)
        for z in [mov, marca, vert, verde, oro, n1, n3, nsum]:
            z.clear_updaters()
        extra = [m for m in self.mobjects if m not in self.fijos + [self.titulo]]
        meta = pos(distancia(60), 0, 0.34)
        texto = pos(txt("¿Cómo lo demostramos para todo número real?", 29, GRIS), 0, -1.18)
        self.play(FadeOut(Group(*extra)), run_time=0.52)
        self.play(Write(meta), run_time=1.41)
        self.en(0.71)
        self.play(entra(texto), run_time=0.68)
        self.cerrar()


class P12(Pizarra):
    def construct(self):
        self.abrir("La desigualdad triangular")
        self.voz("a")
        regla1 = pos(mat(r"|u|", "+", r"|v|", r"\ge", r"|u+v|", f=50, cols={0: MENTA, 2: ORO}), 0, 1.43)
        self.en(0.21)
        self.play(Write(regla1[:3]), run_time=1.42)
        self.en(0.54)
        self.play(Write(regla1[3:]), run_time=1.56)
        self.add(regla1)
        linea = regla(-6.35, 6.35, 0.72)
        self.en(0.83)
        self.play(Create(linea), run_time=0.52)
        self.voz("b")
        extremos = pos(mat(r"|x-1|", "+", r"|x-3|", f=48, cols={0: MENTA, 2: ORO}), 0, -0.02)
        self.play(Write(extremos), run_time=1.21)
        pista = pos(txt("Queremos que las dos x se cancelen.", 28, GRIS), 0, -1.74)
        self.en(0.53)
        self.play(entra(pista), run_time=0.67)
        self.voz("c")
        self.rastro(extremos[2], ORO, 1.19)
        sim = pos(mat(r"|x-3|", "=", r"|3-x|", f=46, c=ORO), 0, -1.72)
        self.en(0.33)
        self.play(FadeOut(pista), Write(sim), run_time=1.22)
        self.en(0.76)
        self.play(Create(sub(sim[2], ORO)), run_time=0.55)
        self.voz("d")
        esc = pos(mat(r"|x-1|", "+", r"|3-x|", f=47, cols={0: MENTA, 2: ORO}), 0, -0.02)
        anteriores = [
            m for m in self.mobjects if m not in self.fijos + [self.titulo, regla1, linea, extremos]
        ]
        self.play(ReplacementTransform(extremos, esc), FadeOut(Group(*anteriores)), run_time=1.03)
        uv = pos(mat(r"u=x-1", r"\qquad", r"v=3-x", f=37, cols={0: MENTA, 2: ORO}), 0, -1.38)
        self.en(0.22)
        self.play(entra(uv), run_time=0.68)
        self.en(0.53)
        desigual = pos(
            mat(
                r"|x-1|",
                "+",
                r"|3-x|",
                r"\ge",
                r"|(",
                "x",
                "-1)",
                "+",
                "(3",
                "-",
                "x",
                r")|",
                f=46,
                cols={0: MENTA, 2: ORO, 5: MENTA, 9: ORO, 10: ORO},
            ),
            0,
            -0.09,
        )
        self.play(FadeOut(uv), esc.animate.move_to(desigual[:3].get_center()), run_time=0.57)
        self.remove(esc)
        self.add(desigual[:3])
        self.en(0.66)
        self.play(Write(desigual[3:]), run_time=1.94)
        self.voz("e")
        cancel = VGroup(tachar(desigual[5]), tachar(desigual[9:11]))
        self.play(Create(cancel), run_time=0.92)
        z = pos(mat(r"|3-1|", "=", "2", f=47, cols={2: MENTA}), 0, -1.33)
        self.en(0.42)
        self.play(Write(z[0]), run_time=0.93)
        self.en(0.79)
        self.play(Write(z[1:]), run_time=0.62)
        self.voz("f")
        final = pos(distancia(54), 0, -0.61)
        todos = pos(mat(r"\forall x\in\mathbb R", f=37, c=GRIS), 0, -1.87)
        todo = [m for m in self.mobjects if m not in self.fijos + [self.titulo, regla1, linea]]
        self.play(FadeOut(Group(*todo)), run_time=0.48)
        self.play(Write(final), run_time=1.49)
        self.en(0.51)
        self.play(Create(foco(final, MENTA, 0.19)), run_time=0.56)
        self.en(0.72)
        self.play(entra(todos), run_time=0.53)
        self.cerrar(0.95)


class P13(Pizarra):
    def construct(self):
        self.abrir("¿Cuándo se alcanza la igualdad?")
        self.voz("a")
        d = pos(distancia(45), 0, 1.41)
        self.play(entra(d), run_time=0.55)
        medio = pos(mat(r"|x-2|", f=44, c=AZUL), 0, 0.22)
        self.en(0.20)
        self.play(Write(medio), run_time=0.65)
        ampliada = pos(
            mat(
                r"|x-1|",
                "+",
                r"|x-3|",
                "+",
                r"|x-2|",
                r"\ge",
                "2",
                "+",
                r"|x-2|",
                f=42,
                cols={0: MENTA, 2: ORO, 4: AZUL, 8: AZUL},
            ),
            0,
            0.19,
        )
        self.en(0.47)
        self.play(TransformFromCopy(d, ampliada), FadeOut(medio), run_time=1.29)
        self.voz("b")
        reord = pos(
            mat(
                r"|x-1|",
                "+",
                r"|x-2|",
                "+",
                r"|x-3|",
                r"\ge",
                "2",
                "+",
                r"|x-2|",
                f=42,
                cols={0: MENTA, 2: AZUL, 4: ORO, 8: AZUL},
            ),
            0,
            0.19,
        )
        self.play(TransformMatchingTex(ampliada, reord, path_arc=0.72), run_time=1.43)
        self.en(0.31)
        self.play(Create(sub(reord[:5], GRIS)), run_time=0.6)
        self.en(0.56)
        self.play(Create(sub(reord[6:], AZUL)), run_time=0.63)
        self.voz("c")
        p = pos(mat(r"|x-2|\ge 0", f=39, c=AZUL), 0, -0.94)
        self.play(Write(p), run_time=1.06)
        q = pos(enunciado(48), 0, -2.14)
        self.en(0.34)
        self.play(Write(q), run_time=1.42)
        self.en(0.64)
        self.play(Create(foco(q, MENTA, 0.16)), run_time=0.73)
        self.voz("d")
        resto = [o for o in self.mobjects if o not in self.fijos + [self.titulo]]
        self.play(FadeOut(Group(*resto)), run_time=0.42)
        defi = pos(
            mat(
                "F(x)",
                "=",
                r"|x-1|",
                "+",
                r"|x-2|",
                "+",
                r"|x-3|",
                f=41,
                cols={2: MENTA, 4: AZUL, 6: ORO},
            ),
            0,
            1.42,
        )
        self.play(entra(defi), run_time=0.6)
        pregunta = pos(mat(r"F(x)=2\,?", f=49, c=GRIS), 0, 0.00)
        self.en(0.54)
        self.play(Write(pregunta), run_time=0.74)
        self.voz("e", 1.04)
        imp = pos(
            mat(
                r"x\ne2",
                r"\ \Longrightarrow\ ",
                r"|x-2|>0",
                r"\ \Longrightarrow\ ",
                r"F(x)>2",
                f=43,
                cols={1: EJE, 2: AZUL, 3: EJE},
            ),
            0,
            0.22,
        )
        self.play(FadeOut(pregunta), Write(imp[0]), run_time=0.68)
        self.en(0.19)
        self.play(Write(imp[1:3]), run_time=1.11)
        self.en(0.46)
        self.play(Write(imp[3:]), run_time=0.97)
        probar = pos(
            mat(
                "F(2)",
                "=",
                r"|2-1|",
                "+",
                r"|2-2|",
                "+",
                r"|2-3|",
                f=42,
                cols={2: MENTA, 4: AZUL, 6: ORO},
            ),
            0,
            -1.04,
        )
        self.en(0.69)
        self.play(Write(probar), run_time=1.51)
        self.voz("f")
        v = pos(
            mat("F(2)", "=", "1", "+", "0", "+", "1", "=", "2", f=49, cols={2: MENTA, 4: AZUL, 6: ORO}),
            0,
            -1.04,
        )
        self.en(0.15)
        self.play(ReplacementTransform(probar, v), run_time=1.37)
        self.en(0.54)
        eq = pos(mat(r"F(x)=2", r"\quad\Longleftrightarrow\quad", "x=2", f=44, c=MENTA), 0, -2.33)
        self.play(Write(eq), run_time=1.16)
        self.play(Create(foco(eq, MENTA, 0.14)), run_time=0.57)
        self.cerrar(1.26)
