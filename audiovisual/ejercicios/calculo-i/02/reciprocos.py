"""Ejercicio 2. La reciprocidad reduce el grado y la simetría, el dominio de estudio."""

from pizarra import *

A = r"\left|\frac{x-1}{x+1}\right|"
B = r"\left|\frac{x+1}{x-1}\right|"


def cociente(n, d, color):
    """Conservar numerador y denominador como objetos separables para el intercambio."""
    num, den = mat(n, f=45, c=color), mat(d, f=45, c=color)
    w = max(num.width, den.width) / 2 + 0.105
    linea = regla(-w, w, 0, color, 2.8)
    num.next_to(linea, UP, buff=0.105)
    den.next_to(linea, DOWN, buff=0.105)
    alto = max(num.get_top()[1], -den.get_bottom()[1]) + 0.08
    barras = VGroup(
        *[
            Line(coord(x, -alto), coord(x, alto), color=color, stroke_width=2.8)
            for x in (-w - 0.09, w + 0.09)
        ]
    )
    return VGroup(num, den, linea, barras)


def limpiar(escena, *salvar):
    """Agrupar el contenido transitorio sin arrastrar la cabecera ni el título."""
    fijos = [*escena.fijos, escena.titulo, *salvar]
    return Group(*[o for o in escena.mobjects if o not in fijos])


class P06(Pizarra):
    def construct(self):
        self.abrir("Dos cocientes recíprocos")
        self.voz("a")
        a = cociente("x-1", "x+1", MENTA)
        b = cociente("x+1", "x-1", ORO)
        mas = mat("+", f=47)
        cota = mat(r"\le", r"\frac52", f=49)
        fila = pos(VGroup(a, mas, b, cota).arrange(RIGHT, buff=0.33), 0, 1.05)
        self.play(Write(a), run_time=1.07)
        self.en(0.25)
        self.play(FadeIn(mas), Write(b), run_time=1.17)
        self.en(0.57)
        self.play(Write(cota), run_time=1.08)
        self.en(0.77)
        self.rastro(cota, AZUL, 0.91)

        self.voz("b")
        restricciones = VGroup()
        for x, etiqueta in ((a, r"x\ne -1"), (b, r"x\ne 1")):
            z = pos(mat(etiqueta, f=36, c=ROSA), x.get_x(), -0.56)
            restricciones.add(z)
        self.play(
            Indicate(a[1], color=ROSA, scale_factor=1.08),
            Indicate(b[1], color=ROSA, scale_factor=1.08),
            run_time=1.03,
        )
        self.en(0.37)
        self.play(TransformFromCopy(a[1], restricciones[0]), run_time=1.13)
        self.en(0.74)
        self.play(TransformFromCopy(b[1], restricciones[1]), run_time=0.99)

        self.voz("c")
        self.play(
            ShowPassingFlash(foco(a[0], AZUL, 0.057), time_width=1.4),
            ShowPassingFlash(foco(b[1], AZUL, 0.057), time_width=1.4),
            run_time=1.25,
        )
        self.en(0.34)
        self.play(
            ShowPassingFlash(foco(a[1], AZUL, 0.057), time_width=1.4),
            ShowPassingFlash(foco(b[0], AZUL, 0.057), time_width=1.4),
            run_time=1.25,
        )
        inv = pos(mat(A, r"\cdot", B, "=1", f=41, cols={0: MENTA, 2: ORO}), 0, -1.93)
        self.en(0.62)
        self.play(TransformFromCopy(a, inv[0]), TransformFromCopy(b, inv[2]), run_time=0.81)
        self.play(Write(inv[1]), Write(inv[3]), run_time=0.59)

        self.voz("d")
        variable = pos(mat("t", "=", A, f=44, cols={0: MENTA, 2: MENTA}), -3.05, -1.91)
        positivo = mat(">0", f=41, c=MENTA).next_to(variable, RIGHT, buff=0.18)
        self.play(FadeOut(inv), run_time=0.39)
        self.play(TransformFromCopy(a, variable[2]), Write(variable[:2]), run_time=1.34)
        self.en(0.43)
        self.play(Write(positivo), run_time=0.74)
        self.en(0.69)
        self.rastro(restricciones, ROSA, 1.12)

        self.voz("e")
        inverso = pos(mat(B, "=", r"\frac1t", f=44, cols={0: ORO, 2: ORO}), 3.03, -1.91)
        self.play(TransformFromCopy(b, inverso[0]), run_time=0.93)
        self.en(0.24)
        self.play(Write(inverso[1:]), run_time=1.05)
        final = pos(
            mat("t", "+", r"\frac1t", r"\le", r"\frac52", f=53, cols={0: MENTA, 2: ORO}),
            0,
            1.01,
        )
        dom = pos(mat(r"x\ne\pm1", f=33, c=ROSA), 0, -0.57)
        self.en(0.51)
        self.play(
            ReplacementTransform(fila[0], final[0]),
            ReplacementTransform(mas, final[1]),
            ReplacementTransform(b, final[2]),
            ReplacementTransform(cota, final[3:]),
            ReplacementTransform(restricciones, dom),
            run_time=1.28,
        )
        self.en(0.80)
        self.play(Create(foco(final, AZUL, 0.17)), run_time=0.79)
        self.cerrar(1.15)


class P07(Pizarra):
    def construct(self):
        self.abrir("¿Qué valores puede tomar t?")
        self.voz("a")
        ine = pos(
            mat("t", "+", r"\frac1t", r"\le", r"\frac52", f=48, cols={0: MENTA, 2: ORO}),
            -2.36,
            1.12,
        )
        oper = pos(mat(r"\times\,2t", f=39, c=AZUL), 1.02, 1.12)
        signo = pos(mat("2t>0", f=37, c=MENTA), 3.71, 1.12)
        self.play(FadeIn(ine), run_time=0.59)
        self.en(0.21)
        self.play(Write(oper), run_time=0.79)
        self.en(0.41)
        self.play(Write(signo), run_time=0.90)
        paso = pos(mat("2t^2", "+2", r"\le", "5t", f=49, cols={2: AZUL}), 0, -0.65)
        self.en(0.61)
        self.play(ReplacementTransform(ine.copy(), paso), run_time=1.15)
        self.play(Create(sub(paso[2], AZUL)), run_time=0.5)

        self.voz("b")
        trin = pos(mat("2t^2", "-5t", "+2", r"\le 0", f=46), 0, 1.38)
        producto = pos(mat("(2t-1)", "(t-2)", r"\le0", f=49, cols={0: MENTA, 1: ORO}), 0, -0.06)
        self.play(
            FadeOut(limpiar(self, paso)),
            ReplacementTransform(paso, trin),
            run_time=1.16,
        )
        self.en(0.28)
        self.rastro(trin[1], AZUL, 0.81)
        self.en(0.56)
        self.play(ReplacementTransform(trin.copy(), producto), run_time=1.24)
        self.en(0.82)
        self.play(Create(sub(producto[0], MENTA)), Create(sub(producto[1], ORO)), run_time=0.53)
        central = pos(mat(r"-4t", r"-t", "=", "-5t", f=37, cols={0:MENTA,1:ORO,3:AZUL}),0,-1.54)
        self.play(Write(central), run_time=.78)
        self.wait(1.72)

        self.voz("c")
        self.play(
            FadeOut(limpiar(self, producto)),
            producto.animate.move_to(coord(0, 1.49)),
            run_time=0.66,
        )
        raices = VGroup(
            pos(mat(r"2t-1=0\iff t=\tfrac12", f=39, c=MENTA), -3.19, 0.07),
            pos(mat(r"t-2=0\iff t=2", f=39, c=ORO), 3.19, 0.07),
        )
        self.play(TransformFromCopy(producto[0], raices[0]), run_time=1.16)
        self.en(0.54)
        self.play(TransformFromCopy(producto[1], raices[1]), run_time=1.23)
        self.en(0.85)
        self.play(FadeOut(raices), run_time=0.45)

        self.voz("d")
        xs = [-2.21, 1.00, 4.21]
        tabla = VGroup(regla(-5.86, 5.86, 0.15), regla(-5.86, 5.86, -1.29))
        for x in [-3.81, -0.605, 2.605]:
            tabla.add(Line(coord(x, 0.92), coord(x, -1.29), color=TRAZO, stroke_width=2))
        nombres = VGroup(
            pos(mat("2t-1", f=36, c=MENTA), -4.86, -0.22),
            pos(mat("t-2", f=36, c=ORO), -4.86, -0.92),
        )
        cotas = VGroup(
            *[
                pos(mat(tex, f=33, c=GRIS), x, 0.60)
                for x, tex in zip(xs, (r"0<t<\tfrac12", r"\tfrac12<t<2", "t>2"))
            ]
        )
        signos = VGroup(
            *[
                VGroup(pos(mat(u, f=41, c=MENTA), xx, -0.22), pos(mat(v, f=41, c=ORO), xx, -0.92))
                for xx, (u, v) in zip(xs, ("--", "+-", "++"))
            ]
        )
        self.play(FadeIn(tabla), FadeIn(cotas), FadeIn(nombres), run_time=0.81)
        self.en(0.21)
        self.play(Write(signos[1]), run_time=0.72)
        self.en(0.37)
        self.rastro(signos[1], AZUL, 0.89)
        self.en(0.59)
        self.play(Write(signos[0]), Write(signos[2]), run_time=1.00)
        self.en(0.82)
        self.play(Indicate(signos[0], color=PAPEL), Indicate(signos[2], color=PAPEL), run_time=0.8)

        self.voz("e")
        respuesta = pos(
            mat(r"\frac12", r"\le", "t", r"\le", "2", f=44, cols={0: MENTA, 4: ORO}),
            0,
            -2.15,
        )
        self.rastro(producto[2], AZUL, 0.99)
        self.en(0.26)
        self.play(
            Create(foco(VGroup(cotas[1], signos[1]), AZUL, 0.10)),
            VGroup(signos[0], signos[2]).animate.set_opacity(0.43),
            run_time=0.81,
        )
        self.en(0.54)
        self.play(TransformFromCopy(cotas[1], respuesta), run_time=1.19)
        self.en(0.80)
        self.play(
            Indicate(respuesta[1], color=MENTA), Indicate(respuesta[3], color=ORO), run_time=0.89
        )
        self.cerrar(1.17)


class P08(Pizarra):
    def construct(self):
        self.abrir("La simetría de la suma")
        self.voz("a")
        suma = pos(
            mat("S(x)", "=", A, "+", B, f=43, cols={2: MENTA, 4: ORO}),
            0,
            1.24,
        )
        negada = pos(
            mat(
                "S(-x)",
                "=",
                r"\left|\frac{-x-1}{-x+1}\right|",
                "+",
                r"\left|\frac{-x+1}{-x-1}\right|",
                f=43,
                cols={2: ORO, 4: MENTA},
            ),
            0,
            -0.48,
        )
        self.play(Write(suma), run_time=1.19)
        self.en(0.42)
        self.play(Write(negada[:2]), run_time=0.79)
        self.en(0.66)
        self.play(Write(negada[2:]), run_time=1.37)
        self.voz("b", pausa=1.10)
        intercambio = pos(
            mat("S(-x)", "=", B, "+", A, f=43, cols={2: ORO, 4: MENTA}),
            0,
            -0.48,
        )
        self.play(ReplacementTransform(negada, intercambio), run_time=1.01)
        # Las fracciones conservan su color al permutarse.
        self.play(
            Indicate(suma[2], color=MENTA),
            Indicate(intercambio[4], color=MENTA),
            Indicate(suma[4], color=ORO),
            Indicate(intercambio[2], color=ORO),
            run_time=1.03,
        )
        par = pos(mat("S(-x)=S(x)", f=41, c=AZUL), -2.9, -2.2)
        mitad = pos(mat(r"x\ge0,\quad x\ne1", f=39, c=PAPEL), 2.74, -2.2)
        self.en(0.36)
        self.play(Write(par), run_time=0.94)
        self.en(0.61)
        self.play(Write(mitad), run_time=1.1)
        self.en(0.83)
        self.rastro(mitad, AZUL, 0.91)

        self.voz("c")
        self.play(FadeOut(limpiar(self)), run_time=0.34)
        self.play(FadeIn(pos(mitad, 2.93, 1.54)), run_time=0.37)
        # Dibujar las dos distancias desde el mismo extremo, a escala.
        y = 0.58
        xs = [-3.9, -1.3, 1.3, 3.9]
        eje = ejes(-5.6, 5.6, y)
        puntos = VGroup(*[raya(coord(z, y)) for z in xs])
        etiquetas = VGroup(
            *[
                pos(mat(z, f=34, c=GRIS if z != "x" else PAPEL), x, y - 0.39)
                for x, z in zip(xs, ("-1", "0", "1", "x"))
            ]
        )
        guias = VGroup(
            *[
                DashedLine(
                    coord(x, -0.09), coord(x, h), color=EJE, stroke_width=1.7, dash_length=0.057
                )
                for x, h in ((xs[0], -1.55), (xs[2], -0.63), (xs[3], -1.55))
            ]
        )
        self.play(Create(eje), FadeIn(puntos), FadeIn(etiquetas), run_time=0.78)
        encaje = pos(
            mat(r"-(x+1)", r"\le x-1\le", "x+1", f=36, cols={0: ORO, 2: ORO}),
            -2.80,
            1.54,
        )
        self.play(Create(guias), Write(encaje), run_time=0.69)
        corto = DoubleArrow(
            coord(xs[2], -0.63),
            coord(xs[3], -0.63),
            buff=0,
            color=MENTA,
            stroke_width=4.4,
            tip_length=0.14,
        )
        largo = DoubleArrow(
            coord(xs[0], -1.55),
            coord(xs[3], -1.55),
            buff=0,
            color=ORO,
            stroke_width=4.4,
            tip_length=0.14,
        )
        et1 = mat(r"|x-1|", f=35, c=MENTA).next_to(corto, LEFT, buff=0.24)
        et2 = mat(r"x+1", f=35, c=ORO).next_to(largo, LEFT, buff=0.24)
        self.en(0.36)
        self.play(Create(corto), Write(et1), run_time=0.91)
        self.en(0.59)
        self.play(Create(largo), Write(et2), run_time=0.97)
        distancias = pos(mat(r"|x-1|", r"\le", "x+1", f=42, cols={0: MENTA, 2: ORO}), 0, -2.34)
        self.en(0.78)
        self.play(
            TransformFromCopy(et1, distancias[0]),
            TransformFromCopy(et2, distancias[2]),
            Write(distancias[1]),
            run_time=0.95,
        )

        self.voz("d")
        razon = pos(
            mat("t", "=", r"\frac{|x-1|}{x+1}", r"\le1", f=47, cols={0: MENTA, 3: AZUL}),
            -2.8,
            1.17,
        )
        self.play(
            FadeOut(limpiar(self, mitad, *distancias)),
            mitad.animate.move_to(coord(2.93, 1.15)),
            ReplacementTransform(distancias, razon),
            run_time=1.18,
        )
        self.en(0.25)
        self.rastro(razon[3], AZUL, 0.81)
        cadena = pos(
            mat(
                r"\tfrac12\le t",
                r"\qquad\text{y}\qquad",
                r"t\le1",
                r"\le2",
                f=47,
                cols={0: MENTA, 2: AZUL, 3: ORO},
            ),
            0,
            -0.62,
        )
        self.en(0.48)
        meta = pos(txt("Condiciones", 25, GRIS), -4.5, -0.62)
        self.play(FadeIn(meta), Write(cadena), run_time=1.13)
        self.en(0.75)
        etiqueta = pos(txt("La cota superior es automática.", 27, ORO), 0, -1.98)
        self.play(Create(sub(cadena[2:], ORO)), entra(etiqueta), run_time=0.82)

        self.voz("e")
        cota = pos(mat(r"\frac{|x-1|}{x+1}", r"\ge", r"\frac12", f=48, cols={2: MENTA}), 0, -0.48)
        self.play(FadeOut(limpiar(self, razon, mitad)), run_time=0.36)
        self.play(FadeIn(cota), run_time=0.48)
        positivo = pos(mat("x+1>0", f=39, c=ORO), 2.93, -0.49)
        self.en(0.28)
        self.play(Write(positivo), run_time=0.79)
        self.en(0.50)
        oper = pos(mat(r"\times\,2(x+1)", f=34, c=AZUL), -3.24, -0.49)
        self.play(Write(oper), run_time=0.83)
        final = pos(mat("2|x-1|", r"\ge", "x+1", f=51, cols={0: MENTA, 2: ORO}), 0, -2.1)
        self.en(0.66)
        self.play(ReplacementTransform(cota.copy(), final), run_time=1.08)
        self.en(0.85)
        self.play(Create(foco(final, AZUL)), run_time=0.61)
        # En una desigualdad numérica se ven las dos semirrectas sin álgebra adicional.
        self.voz("f")
        self.play(FadeOut(limpiar(self, final)), final.animate.move_to(coord(0, 1.38)), run_time=.81)
        linea = regla(-6.05, 6.05, .73)
        consejo = izq(nota("PARA REPASAR", 20, ORO), -5.87, .17)
        tema = izq(txt("El valor absoluto como distancia", 26, PAPEL, weight=MEDIUM), -5.87, -.41)
        self.en(.36)
        self.play(Create(linea), entra(consejo), run_time=.64)
        self.play(entra(tema), run_time=.65)
        self.voz("g")
        ejemplo = pos(mat("|z|", r"\ge", "3", f=52, cols={0:MENTA, 2:ORO}), 3.54, -.11)
        altura = -1.63
        eje = ejes(-5.82, 5.82, altura)
        marcas = VGroup(*[raya(coord(i,altura),.07) for i in range(-5,6)])
        etiquetas = VGroup(*[pos(mat(str(i),f=34,c=GRIS),i,altura-.40) for i in [-3,0,3]])
        self.play(Write(ejemplo), run_time=1.18)
        self.en(.32)
        self.play(Create(eje), FadeIn(marcas), FadeIn(etiquetas), run_time=1.13)
        self.en(.71)
        self.resaltar(etiquetas[1], PAPEL)

        self.voz("h")
        def rayos(s, color):
            p, q = coord(3*s,altura), coord(5.82*s,altura)
            punto = Dot(p, radius=.091, color=color)
            rayo = Arrow(p,q, buff=0, color=color, stroke_width=7, tip_length=.20)
            condicion = pos(mat(r"z\ge 3" if s==1 else r"z\le -3", f=37,c=color),
                            s*4.26,altura+.43)
            self.play(FadeIn(punto), GrowArrow(rayo), Write(condicion), run_time=1.08)
        rayos(1,MENTA)
        self.en(.35)
        rayos(-1,ORO)
        self.en(.73)
        self.rastro(final, AZUL, 1.17)
        self.cerrar(1.04)


class P09(Pizarra):
    def construct(self):
        self.abrir("De la semirrecta a la recta completa")
        self.voz("a")
        desigualdad = pos(mat("2|x-1|", r"\ge", "x+1", f=47, cols={0: MENTA, 2: ORO}), -2.58, 1.45)
        dominio = pos(mat(r"x\ge0,\quad x\ne1", f=37, c=GRIS), 2.71, 1.44)
        self.play(FadeIn(desigualdad), FadeIn(dominio), run_time=0.71)
        self.en(0.22)
        self.rastro(desigualdad[0], MENTA, 0.9)
        t1 = pos(mat("2(x-1)", r"\ge", "x+1", f=42), -3.1, 0.24)
        t2 = pos(mat("2(x-1)", r"\le", "-(x+1)", f=42), 3.1, 0.24)
        o = pos(txt("o", 30, GRIS, "Lora"), 0, 0.24)
        self.en(0.44)
        self.play(TransformFromCopy(desigualdad, t1), run_time=0.91)
        self.en(0.69)
        self.play(FadeIn(o), TransformFromCopy(desigualdad, t2), run_time=1.06)

        self.voz("b")
        p1 = pos(mat("2x-2", r"\ge", "x+1", f=39, c=GRIS), -3.1, -0.79)
        p2 = pos(mat("3x", r"\le", "1", f=39, c=GRIS), 3.1, -0.79)
        iz = pos(mat("x", r"\ge", "3", f=49, c=MENTA), -3.1, -1.97)
        de = pos(mat("x", r"\le", r"\tfrac13", f=49, c=ORO), 3.1, -1.97)
        self.play(TransformFromCopy(t1, p1), run_time=0.82)
        self.en(0.20)
        self.play(TransformFromCopy(p1, iz), run_time=0.98)
        # Desplegar los signos de -(x+1) antes de reunir los términos.
        desarrollo = pos(mat("2x-2", r"\le", "-x-1", f=39, c=GRIS), 3.1, -0.79)
        self.en(.49)
        self.play(TransformFromCopy(t2, desarrollo), run_time=.83)
        self.en(.63)
        self.play(ReplacementTransform(desarrollo, p2), run_time=.78)
        self.en(.79)
        self.play(TransformFromCopy(p2, de), run_time=1.02)

        self.voz("c")
        self.play(FadeOut(limpiar(self, iz, de, dominio)), run_time=0.48)
        self.play(
            iz.animate.move_to(coord(-3.1, 1.39)),
            de.animate.move_to(coord(3.1, 1.39)),
            dominio.animate.move_to(coord(0, 0.39)),
            run_time=0.84,
        )
        inter = pos(mat(r"0\le x\le \tfrac13", f=45, c=ORO), 3.1, 1.39)
        self.en(0.26)
        self.play(ReplacementTransform(de, inter), FadeOut(dominio), run_time=0.86)
        y = -0.10
        u = 1.48
        eje = ejes(-6.06, 6.06, y)
        origen = VGroup(raya(coord(0, y)), pos(mat("0", f=31, c=GRIS), 0, y + 0.35))
        self.play(Create(eje), FadeIn(origen), run_time=0.67)
        tramo = regla(0, u / 3, y, ORO, 7)
        cola = Arrow(
            coord(3 * u, y), coord(6.06, y), color=MENTA, stroke_width=6.7, tip_length=0.20, buff=0
        )
        limite1 = pos(mat(r"\tfrac13", f=36, c=ORO), u / 3, y - 0.55)
        limite3 = pos(mat("3", f=36, c=MENTA), 3 * u, y - 0.47)
        p0 = Dot(coord(0, y), radius=0.074, color=ORO)
        p13 = Dot(coord(u / 3, y), radius=0.087, color=ORO)
        p3 = Dot(coord(3 * u, y), radius=0.087, color=MENTA)
        self.en(0.59)
        self.play(Create(tramo), FadeIn(p0, p13), Write(limite1), run_time=0.73)
        self.en(0.81)
        self.play(GrowArrow(cola), FadeIn(p3), Write(limite3), run_time=0.84)

        self.voz("d")
        # La misma escala a ambos lados del origen. Solo cambian de signo las abscisas.
        ref1 = regla(0, -u / 3, y, ORO, 7)
        ref3 = Arrow(
            coord(-3 * u, y),
            coord(-6.06, y),
            color=MENTA,
            stroke_width=6.7,
            tip_length=0.20,
            buff=0,
        )
        menos1 = pos(mat(r"-\tfrac13", f=36, c=ORO), -u / 3, y - 0.55)
        menos3 = pos(mat("-3", f=36, c=MENTA), -3 * u, y - 0.47)
        q13 = Dot(coord(-u / 3, y), radius=0.087, color=ORO)
        q3 = Dot(coord(-3 * u, y), radius=0.087, color=MENTA)
        self.play(FadeOut(iz, inter), Indicate(origen, color=AZUL), run_time=0.69)
        self.en(0.16)
        self.play(
            ReplacementTransform(cola.copy(), ref3, path_arc=0.61),
            ReplacementTransform(p3.copy(), q3, path_arc=0.61),
            ReplacementTransform(tramo.copy(), ref1, path_arc=-1.44),
            ReplacementTransform(p13.copy(), q13, path_arc=-1.44),
            run_time=1.41,
        )
        self.play(Write(menos1), Write(menos3), FadeOut(p0), run_time=0.55)
        sol = pos(
            mat(
                r"(-\infty,-3]",
                r"\cup",
                r"\left[-\tfrac13,\tfrac13\right]",
                r"\cup",
                r"[3,+\infty)",
                f=45,
                cols={0: MENTA, 2: ORO, 4: MENTA},
            ),
            0,
            -1.98,
        )
        self.en(0.54)
        self.play(Write(sol[2]), run_time=0.72)
        self.en(0.71)
        self.play(Write(sol[:2]), Write(sol[3:]), run_time=0.89)
        self.play(Create(foco(sol, AZUL, 0.18)), run_time=0.54)

        self.voz("e")
        comprueba = pos(
            mat(
                r"x\in\left\{\tfrac13,3\right\}",
                r"\quad\Longrightarrow\quad",
                r"S(x)=",
                r"\frac12",
                "+",
                "2",
                r"=\frac52",
                f=43,
                cols={3: MENTA, 5: ORO, 6: AZUL},
            ),
            0,
            1.36,
        )
        self.play(
            Write(comprueba[0]),
            Indicate(p13, color=PAPEL, scale_factor=1.7),
            Indicate(p3, color=PAPEL, scale_factor=1.7),
            run_time=1.17,
        )
        self.en(0.33)
        self.play(FadeIn(comprueba[1:6]), run_time=0.46)
        self.en(0.46)
        self.rastro(comprueba[3], MENTA, 0.87)
        self.en(0.68)
        self.rastro(comprueba[5], ORO, 0.82)
        self.en(0.87)
        self.play(Write(comprueba[6]), run_time=0.69)
        self.cerrar(1.94)
