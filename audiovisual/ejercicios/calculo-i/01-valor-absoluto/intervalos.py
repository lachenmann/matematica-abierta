from pizarra import *


class P08(Pizarra):
    """Las dos cotas y el sentido de las desigualdades al llevarlas a cero."""

    def construct(self):
        self.abrir("Otra solución, sin elevar al cuadrado")
        self.voz("a")
        ini = pos(fraccion(56), 0, 0.43)
        self.play(Write(ini), run_time=1.34)
        self.en(0.50)
        defin = pos(mat(r"R(x)", "=", r"\frac{x^2-4x+3}{x^2+4x}", f=43, cols={0: AZUL}), -2.80, 1.39)
        dom = pos(mat(r"x\ne -4,\quad x\ne 0", f=36, c=GRIS), 3.16, 1.39)
        val = pos(mat(r"|R(x)|", "<", "1", f=49, cols={1: ORO, 2: ORO}), 0, -0.23)
        self.play(ReplacementTransform(ini, val), Write(defin), run_time=1.30)
        self.play(entra(dom), run_time=0.60)
        self.voz("b")
        dob = pos(
            mat(r"-1", "<", r"R(x)", "<", "1", f=49, cols={0: ORO, 1: ORO, 2: AZUL, 3: MENTA, 4: MENTA}),
            2.50,
            -0.19,
        )
        iff = pos(mat(r"\iff", f=41, c=EJE), -0.48, -0.19)
        self.play(val.animate.move_to(coord(-3.05, -0.19)), run_time=0.82)
        self.en(0.24)
        self.play(FadeIn(iff), Write(dob), run_time=1.28)
        h = -1.8
        eje = ejes(-5.13, 5.13, h)
        marcas = VGroup(
            *[pos(mat(t, f=31, c=GRIS), x, h - 0.44) for t, x in [("-1", -2.54), ("0", 0), ("1", 2.54)]]
        )
        tramo = regla(-2.54, 2.54, h, AZUL, 6)
        iz = anillo(coord(-2.54, h), ORO, 0.11)
        de = anillo(coord(2.54, h), MENTA, 0.11)
        self.en(0.41)
        self.play(Create(eje), Create(raya(coord(0, h))), FadeIn(marcas), run_time=0.72)
        self.play(Create(tramo), Create(iz), Create(de), run_time=1.03)
        self.en(0.73)
        self.play(
            Indicate(iz, scale_factor=1.56, color=ORO),
            Indicate(de, scale_factor=1.56, color=MENTA),
            run_time=1.17,
        )
        self.voz("c")
        resto = [m for m in self.mobjects if m not in self.fijos + [self.titulo, dob]]
        self.play(FadeOut(Group(*resto)), dob.animate.move_to(coord(0, 1.51)), run_time=0.86)
        self.play(Create(sub(dob[:2], ORO)), Create(sub(dob[3:], MENTA)), run_time=0.58)
        divisor = Line(coord(0, 0.75), coord(0, -2.59), stroke_width=2, color=TRAZO)
        self.play(Create(divisor), run_time=0.59)
        self.en(0.45)
        self.rastro(dob[2:], MENTA, 1.12)
        sup = pos(mat("R(x)", "<", "1", f=46, cols={0: AZUL, 1: MENTA, 2: MENTA}), 3.16, 0.31)
        self.en(0.73)
        self.play(TransformFromCopy(dob[2:], sup), run_time=0.94)
        self.voz("d")
        menos = pos(
            mat("R(x)", "-1", "<", "1", "-1", f=43, cols={0: AZUL, 1: MENTA, 4: MENTA}), 3.16, -0.79
        )
        self.play(TransformFromCopy(sup, VGroup(menos[0], menos[2], menos[3])), run_time=0.67)
        self.play(Write(menos[1]), Write(menos[4]), run_time=0.67)
        self.en(0.39)
        um = sub(menos[3:], MENTA)
        self.play(Create(um), run_time=0.50)
        d = pos(mat("R(x)", "-1", "<", "0", f=48, c=MENTA), 3.16, -1.89)
        self.en(0.55)
        self.play(Write(d[:2]), run_time=1.14)
        self.en(0.82)
        self.play(Write(d[2:]), run_time=0.71)
        self.voz("e")
        ds = pos(mat(r"1-R(x)", ">", "0", f=45, c=PAPEL), 3.16, -1.89)
        self.resaltar(d[2], PAPEL)
        self.en(0.30)
        a = pos(mat(r"\times\,(-1)", f=31, c=ORO), 4.59, -0.92)
        b = pos(mat(r"\Updownarrow", f=35, c=EJE), 3.16, -0.92)
        self.play(FadeOut(menos, um), d.animate.move_to(coord(3.16, -0.25)), FadeOut(sup), run_time=0.89)
        self.play(FadeIn(a), Write(b), run_time=0.78)
        self.en(0.67)
        self.play(TransformFromCopy(d, ds), run_time=1.24)
        self.play(Indicate(ds[1], color=MENTA, scale_factor=1.29), run_time=0.86)
        self.voz("f")
        self.play(
            FadeOut(a, b, ds),
            d.animate.move_to(coord(3.16, -1.89)),
            FadeIn(sup, menos),
            ShowPassingFlash(foco(dob[:3], ORO), time_width=1.2),
            run_time=1.0,
        )
        inf = pos(mat("R(x)", ">", "-1", f=46, cols={0: AZUL, 1: ORO, 2: ORO}), -3.16, 0.31)
        self.play(TransformFromCopy(dob[:3], inf), run_time=1.04)
        suma = pos(
            mat("R(x)", "+1", ">", "-1", "+1", f=43, cols={0: AZUL, 1: ORO, 4: ORO}), -3.16, -0.79
        )
        self.en(0.37)
        self.play(TransformFromCopy(inf, VGroup(suma[0], suma[2], suma[3])), run_time=0.82)
        self.en(0.54)
        self.play(Write(suma[1]), Write(suma[4]), run_time=0.76)
        i = pos(mat("R(x)", "+1", ">", "0", f=48, c=ORO), -3.16, -1.89)
        self.en(0.76)
        self.play(Write(i), run_time=1.11)
        self.en(0.88)
        self.play(Create(foco(i, ORO, 0.15)), Create(foco(d, MENTA, 0.15)), run_time=0.69)
        self.cerrar(1.38)


def cociente(num, den, signo, color):
    """Alinea el signo con la barra, incluso al separar términos para tacharlos."""
    largo = max(num.width, den.width) + 0.26
    barra = regla(-largo / 2, largo / 2, 0, PAPEL, 2)
    num.next_to(barra, UP, buff=0.12)
    den.next_to(barra, DOWN, buff=0.12)
    cero = mat(signo, "0", f=44, c=color).next_to(barra, RIGHT, 0.23)
    return VGroup(num, barra, den, cero)


def fuera_de_cero(y, primera=True):
    """Semirrectas abiertas, a escala común para las dos condiciones."""
    x0, unidad = 2.36, 1.30
    x4 = x0 - 4 * unidad
    x3 = x0 + 3 * unidad / 8
    der, izq = 6.15, -4.23
    c = ORO if primera else MENTA
    eje = ejes(izq, der, y)
    if primera:
        iz = Arrow(
            coord(x4 - 0.095, y), coord(izq, y), buff=0, stroke_width=6.8, tip_length=0.19, color=c
        )
        de = Arrow(
            coord(x0 + 0.095, y), coord(der, y), buff=0, stroke_width=6.8, tip_length=0.19, color=c
        )
        return VGroup(eje, iz, de, anillo(coord(x4, y), c, 0.097), anillo(coord(x0, y), c, 0.097))
    de = Arrow(coord(x3 + 0.095, y), coord(der, y), buff=0, stroke_width=6.8, tip_length=0.19, color=c)
    return VGroup(eje, de, anillo(coord(x3, y), c, 0.097))


class P09(Pizarra):
    def construct(self):
        self.abrir("¿Qué nos dice la suma?")
        self.voz("a")
        cond = pos(mat("R(x)", "+1", ">0", f=48, c=ORO), 0, 1.45)
        self.play(Write(cond), run_time=1.04)
        self.en(0.21)
        self.rastro(cond[1], ORO, 0.89)
        dos = pos(
            mat(r"\frac{x^2-4x+3}{x^2+4x}", "+", r"\frac{x^2+4x}{x^2+4x}", ">0", f=45, cols={2: ORO}),
            0,
            0.02,
        )
        self.en(0.48)
        self.play(Write(dos[:2]), Write(dos[3]), run_time=0.94)
        self.play(TransformFromCopy(cond[1], dos[2]), run_time=1.18)
        self.en(0.84)
        self.rastro(dos[2], ORO, 0.81)
        self.voz("b")
        num = mat("x^2", "-4x", "+3", "+", "x^2", "+4x", f=40, cols={1: AZUL, 5: AZUL})
        total = pos(cociente(num, mat("x^2+4x", f=40), ">", ORO), 0, -1.80)
        self.play(TransformFromCopy(dos, total), run_time=1.46)
        self.en(0.30)
        t1, t2 = tachar(num[1]), tachar(num[5])
        self.play(Create(t1), Create(t2), run_time=0.73)
        self.en(0.55)
        simple = pos(cociente(mat("2x^2+3", f=47, c=ORO), mat("x^2+4x", f=47), ">", PAPEL), 0, 0.21)
        self.play(
            FadeOut(dos, t1, t2),
            ReplacementTransform(total, simple),
            cond.animate.shift(UP * 0.11),
            run_time=1.29,
        )
        self.en(0.78)
        self.resaltar(simple[0], ORO)
        self.voz("c")
        numer = pos(mat("2x^2+3", r"\ge 3", ">0", f=40, c=ORO), -3.17, -1.59)
        self.play(TransformFromCopy(simple[0], numer[0]), run_time=0.73)
        self.play(Write(numer[1:]), run_time=0.81)
        self.en(0.44)
        self.rastro(simple[3], PAPEL, 0.90)
        denom = pos(mat("x^2+4x", r"\ \ ?", f=40, cols={1: AZUL}), 3.17, -1.59)
        self.en(0.70)
        self.play(TransformFromCopy(simple[2], denom[0]), Write(denom[1]), run_time=1.03)
        self.voz("d")
        resp = pos(mat("x^2+4x", ">0", f=42, c=AZUL), 3.17, -1.59)
        self.play(ReplacementTransform(denom, resp), run_time=0.82)
        self.en(0.25)
        self.play(FadeOut(cond, simple, numer), resp.animate.move_to(coord(0, 1.46)), run_time=0.98)
        self.en(0.59)
        self.rastro(resp[0], AZUL, 0.95)
        fac = pos(mat("x", "(x+4)", ">0", f=48, c=AZUL), 0, 1.46)
        self.en(0.78)
        self.play(ReplacementTransform(resp, fac), run_time=1.10)
        self.voz("e")
        # Las filas corresponden al signo de cada factor en cada intervalo.
        tab = VGroup(regla(-5.58, 5.58, 0.21), regla(-5.58, 5.58, -1.44))
        for a in (-3.4, -0.36, 2.53):
            tab.add(Line(coord(a, 0.90), coord(a, -1.44), color=TRAZO, stroke_width=2))
        xs = [-1.88, 1.085, 4.055]
        label = VGroup(
            *[pos(mat(t, f=32, c=GRIS), x, 0.58) for x, t in zip(xs, ("x<-4", "-4<x<0", "x>0"))]
        )
        factors = VGroup(
            pos(mat("x", f=35, c=AZUL), -4.53, -0.20), pos(mat("x+4", f=35, c=AZUL), -4.53, -1.00)
        )
        self.play(FadeIn(tab), FadeIn(label), FadeIn(factors), run_time=0.81)
        signos = VGroup(
            *[
                VGroup(
                    *[
                        pos(mat(a, f=43, c=GRIS if j == 1 else ORO), xx, y)
                        for a, y in zip(t, (-0.20, -1.00))
                    ]
                )
                for j, (xx, t) in enumerate(zip(xs, ("--", "-+", "++")))
            ]
        )
        self.en(0.23)
        self.play(
            LaggedStart(*[FadeIn(h, shift=0.08 * UP) for h in signos], lag_ratio=0.23), run_time=1.13
        )
        self.en(0.65)
        self.play(Indicate(signos[0], color=ORO), Indicate(signos[2], color=ORO), run_time=1.03)
        self.voz("f")
        l = foco(VGroup(label[0], signos[0]), ORO, 0.16)
        r = foco(VGroup(label[2], signos[2]), ORO, 0.16)
        self.play(Create(l), run_time=0.76)
        iz = mat(r"(-\infty,-4)", f=44, c=ORO)
        un = mat(r"\cup", f=44)
        de = mat(r"(0,+\infty)", f=44, c=ORO)
        res = pos(VGroup(iz, un, de).arrange(RIGHT, buff=0.21), 0, -2.32)
        self.en(0.16)
        self.play(TransformFromCopy(label[0], iz), run_time=0.92)
        self.en(0.37)
        self.play(Create(r), run_time=0.80)
        self.en(0.52)
        self.play(TransformFromCopy(label[2], de), run_time=0.97)
        self.en(0.72)
        self.play(Write(un), run_time=0.57)
        self.play(Create(sub(res, ORO)), run_time=0.68)
        self.cerrar(1.16)


class P10(Pizarra):
    def construct(self):
        self.abrir("¿Dónde se cumplen las dos condiciones?")
        self.voz("a")
        d = pos(mat("R(x)", "-1", "<0", f=48, c=MENTA), -3.09, 1.44)
        g = pos(mat("x", "(x+4)", ">0", f=44, c=ORO), 3.20, 1.44)
        self.play(Write(d), FadeIn(g), run_time=1.14)
        self.en(0.41)
        self.rastro(d, MENTA, 0.91)
        f = pos(
            mat(
                r"\frac{x^2-4x+3}{x^2+4x}",
                "-",
                r"\frac{x^2+4x}{x^2+4x}",
                "<0",
                f=47,
                cols={1: MENTA, 2: MENTA},
            ),
            0,
            0.00,
        )
        self.en(0.61)
        self.play(Write(f[:2]), run_time=1.03)
        self.play(Write(f[2:]), run_time=1.16)
        self.voz("b")
        expanded = mat(
            "x^2",
            "-4x",
            "+3",
            "-",
            r"(",
            "x^2",
            "+4x",
            r")",
            f=41,
            cols={3: ROSA, 4: MENTA, 5: MENTA, 6: MENTA, 7: MENTA},
        )
        total = pos(cociente(expanded, mat("x^2+4x", f=42), "<", MENTA), 0, -1.76)
        self.play(TransformFromCopy(f, total), run_time=1.39)
        self.en(0.24)
        self.play(Create(sub(expanded[3:], ROSA)), run_time=0.67)
        self.en(0.42)
        exp = mat("x^2", "-4x", "+3", "-", "x^2", "-4x", f=43, cols={1: MENTA, 3: ROSA, 5: MENTA})
        simpl = pos(cociente(exp, mat("x^2+4x", f=42), "<", MENTA), 0, 0.08)
        resto = [o for o in self.mobjects if o not in self.fijos + [self.titulo, d, g]]
        self.play(FadeOut(Group(*resto)), FadeIn(simpl), run_time=0.73)
        self.en(0.545)
        cross1, cross2 = tachar(exp[0]), tachar(exp[4])
        self.play(Create(cross1), Create(cross2), run_time=0.62)
        simple = pos(
            cociente(mat("3-8x", f=50, c=MENTA), mat("x(x+4)", f=50, c=ORO), "<", PAPEL), 0, -0.09
        )
        self.en(0.76)
        self.play(ReplacementTransform(simpl, simple), FadeOut(cross1, cross2), run_time=1.24)
        self.voz("c")
        self.play(Create(sub(g, ORO)), run_time=0.55)
        self.en(0.16)
        mas = pos(mat(">0", f=39, c=ORO), -3.95, -0.46)
        menor = pos(mat("<0", f=39, c=MENTA), -3.95, 0.31)
        line1 = Arrow(
            mas.get_right(),
            simple[2].get_left(),
            buff=0.13,
            color=ORO,
            stroke_width=2.6,
            tip_length=0.14,
        )
        line2 = Arrow(
            menor.get_right(),
            simple[0].get_left(),
            buff=0.13,
            color=MENTA,
            stroke_width=2.6,
            tip_length=0.14,
        )
        self.play(GrowArrow(line1), Write(mas), run_time=0.85)
        self.en(0.53)
        self.rastro(simple[3], PAPEL, 0.91)
        self.en(0.75)
        self.play(GrowArrow(line2), Write(menor), run_time=0.79)
        despeje = pos(mat("3-8x", "<", "0", f=50, c=MENTA), 0, -1.94)
        self.play(Write(despeje), run_time=0.90)
        self.voz("d")
        resto = [o for o in self.mobjects if o not in self.fijos + [self.titulo, despeje]]
        self.play(FadeOut(Group(*resto)), despeje.animate.move_to(coord(0, 1.44)), run_time=0.88)
        op1 = pos(mat("+\\,8x", f=36, c=GRIS), 2.80, 0.87)
        tres = pos(mat("3", "<", "8x", f=50), 0, 0.30)
        self.play(entra(op1), TransformFromCopy(despeje, tres), run_time=1.06)
        self.en(0.40)
        self.resaltar(tres, MENTA)
        op2 = pos(mat(r"\div\,8", f=36, c=GRIS), 2.80, -0.36)
        frac = pos(mat(r"\frac38", "<", "x", f=49, c=MENTA), 0, -1.26)
        self.en(0.597)
        self.play(entra(op2), TransformFromCopy(tres, frac), run_time=1.16)
        sol = pos(mat("x", ">", r"\frac38", f=49, c=MENTA), 0, -1.26)
        self.en(0.805)
        self.play(
            TransformMatchingTex(frac, sol, path_arc=-1.25, transform_mismatches=True), run_time=1.09
        )
        self.voz("e")
        self.rastro(sol, MENTA, 1.19)
        self.en(0.32)
        # Dos rectas a la misma escala permiten leer la intersección sin confundirla con la unión.
        resto = [o for o in self.mobjects if o not in self.fijos + [self.titulo, sol]]
        self.play(
            FadeOut(Group(*resto)), sol.animate.scale(0.84).move_to(coord(-5.49, 0.06)), run_time=0.80
        )
        xs = 2.36 + 1.30 * 3 / 8
        z1 = fuera_de_cero(1.36)
        z2 = fuera_de_cero(0.06, False)
        etiqueta = pos(mat(r"R(x)+1>0", f=30, c=ORO), -5.50, 1.36)
        lim = pos(mat(r"\frac38", f=31, c=MENTA), xs, 0.58)
        self.play(Create(z2[0]), GrowArrow(z2[1]), FadeIn(z2[2]), Write(lim), run_time=0.81)
        self.en(0.56)
        self.play(entra(etiqueta), Create(z1[0]), run_time=0.76)
        men4 = pos(mat("-4", f=31, c=ORO), 2.36 - 4 * 1.30, 0.93)
        cer = pos(mat("0", f=31, c=ORO), 2.36, 0.93)
        self.play(GrowArrow(z1[1]), FadeIn(z1[3]), Write(men4), run_time=0.66)
        self.play(GrowArrow(z1[2]), FadeIn(z1[4]), Write(cer), run_time=0.73)
        self.voz("f")
        # Proyectar la frontera abierta, destacando el tramo común.
        guia = DashedLine(
            coord(xs, 1.02), coord(xs, 1.65), dash_length=0.065, stroke_width=2, color=GRIS
        )
        zona = Rectangle(
            width=6.06 - xs, height=1.82, fill_color=MENTA, fill_opacity=0.12, stroke_width=0
        )
        zona.move_to(coord((xs + 6.06) / 2, 0.71)).set_z_index(-1)
        self.play(Create(guia), run_time=0.74)
        self.en(0.15)
        self.play(
            FadeIn(zona),
            z1[1].animate.set_opacity(0.36),
            z1[3].animate.set_opacity(0.36),
            men4.animate.set_opacity(0.46),
            run_time=1.11,
        )
        self.en(0.37)
        oper = pos(
            mat(
                r"\bigl((-\infty,-4)\cup(0,+\infty)\bigr)",
                r"\ \cap\ ",
                r"\left(\frac38,+\infty\right)",
                f=36,
                cols={0: ORO, 2: MENTA},
            ),
            0,
            -1.07,
        )
        self.play(Write(oper), run_time=1.47)
        resp = pos(mat("S", "=", r"\left(\frac38,+\infty\right)", f=43, c=MENTA), 0, -2.38)
        self.en(0.63)
        self.play(Write(resp), run_time=1.12)
        self.play(Create(foco(resp, MENTA, 0.13)), run_time=0.68)
        self.cerrar(1.46)
