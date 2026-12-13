"""Tercer ejercicio. Condiciones de signo al eliminar dos radicales."""

from pizarra import *


def centrada(f=51):
    return mat(
        r"\sqrt{3+u}", "+", r"\sqrt{3-u}", r"\le", "|u|", f=f, cols={0: AZUL, 2: MENTA, 4: ORO}
    )


class P10(Pizarra):
    def construct(self):
        self.abrir("El centro del dominio")
        self.voz("a")
        ini = pos(
            mat(
                r"\sqrt{x+1}",
                "+",
                r"\sqrt{5-x}",
                r"\le",
                "|x-2|",
                f=54,
                cols={0: AZUL, 2: MENTA, 4: ORO},
            ),
            0,
            1.35,
        )
        self.play(Write(ini), run_time=1.86)
        self.en(0.51)
        lineas = VGroup(sub(ini[0], AZUL), sub(ini[2], MENTA))
        self.play(LaggedStart(*(Create(z) for z in lineas), lag_ratio=0.55), run_time=1.26)
        self.voz("b")
        condiciones = pos(
            mat(r"x+1\ge0", r"\qquad", r"5-x\ge0", f=40, cols={0: AZUL, 2: MENTA}), 0, 0.11
        )
        self.play(FadeOut(lineas), Write(condiciones), run_time=1.40)
        dom = pos(mat(r"-1", r"\le x\le", "5", f=43, cols={0: AZUL, 2: MENTA}), 0, 0.09)
        self.en(0.45)
        self.play(ReplacementTransform(condiciones, dom), run_time=0.85)
        h = -1.37
        escala = 1.55
        eje = ejes(-5.75, 5.75, h)
        puntos = [coord(escala * i, h) for i in (-3, 0, 3)]
        ticks = VGroup(*[raya(coord(escala * i, h), 0.085, EJE) for i in (-2, -1, 1, 2)])
        barra = Line(puntos[0], puntos[2], color=GRIS, stroke_width=5.5)
        extremos = VGroup(
            Dot(puntos[0], color=AZUL, radius=0.095), Dot(puntos[2], color=MENTA, radius=0.095)
        )

        def etiqueta(i, letra, color):
            return pos(mat(letra, f=36, c=color), puntos[i][0], h - 0.43)

        a, b = etiqueta(0, "-1", AZUL), etiqueta(2, "5", MENTA)
        self.play(Create(eje), FadeIn(ticks), run_time=0.6)
        self.play(Create(barra), FadeIn(extremos), Write(a), Write(b), run_time=1.03)

        self.voz("c")
        centro = Dot(puntos[1], color=ORO, radius=0.10)
        c = etiqueta(1, "2", ORO)
        mitades = VGroup(
            *[Line(p, puntos[1], color=ORO, stroke_width=5.5) for p in (puntos[0], puntos[2])]
        )
        self.play(*[ShowPassingFlash(l, time_width=0.82) for l in mitades], run_time=1.4)
        self.en(0.35)
        self.play(GrowFromCenter(centro), Write(c), run_time=0.68)
        self.en(0.61)
        self.rastro(ini[4], ORO)
        self.voz("d")
        cambio = pos(mat("u=x-2", r"\qquad", "x=2+u", f=43, cols={0: ORO, 2: GRIS}), 0, 0.09)
        self.play(FadeOut(dom), Write(cambio[0]), run_time=1.1)
        self.en(0.31)
        self.play(Write(cambio[2]), run_time=0.92)
        aa, cc, bb = etiqueta(0, "-3", AZUL), etiqueta(1, "0", ORO), etiqueta(2, "3", MENTA)
        etiqueta_u = pos(mat(r"-3\le u\le 3", f=38, c=ORO), 0, -0.74)
        self.en(0.56)
        self.play(
            ReplacementTransform(c, cc),
            ReplacementTransform(a, aa),
            ReplacementTransform(b, bb),
            run_time=0.88,
        )
        self.play(Write(etiqueta_u), run_time=0.81)

        self.voz("e")
        reemplazo = pos(
            mat(
                r"\sqrt{(2+u)+1}",
                "+",
                r"\sqrt{5-(2+u)}",
                r"\le",
                r"|u|",
                f=48,
                cols={0: AZUL, 2: MENTA, 4: ORO},
            ),
            0,
            1.35,
        )
        self.play(ReplacementTransform(ini, reemplazo), run_time=1.29)
        self.en(0.45)
        final = pos(centrada(54), 0, 1.35)
        self.play(ReplacementTransform(reemplazo, final), run_time=1.09)
        self.en(0.68)
        self.play(Create(sub(final[0], AZUL)), run_time=0.50)
        self.en(0.84)
        self.play(Create(sub(final[2], MENTA)), run_time=0.50)
        self.cerrar(1.07)


class P11(Pizarra):
    def construct(self):
        self.abrir("El signo antes de elevar al cuadrado")
        self.voz("a")
        ini = pos(centrada(49), 0, 1.43)
        self.play(entra(ini), run_time=0.5)
        llaves = VGroup(*(Brace(z, DOWN, buff=0.065, color=GRIS) for z in (ini[:3], ini[4])))
        signos = VGroup(*(mat(r"\ge 0", f=32, c=GRIS).next_to(z, DOWN, buff=0.075) for z in llaves))
        self.play(Create(llaves), Write(signos), run_time=0.91)
        cuadrado = pos(
            mat(r"\left(\sqrt{3+u}+\sqrt{3-u}\right)^2", r"\le", "|u|^2", f=48, cols={2: ORO}),
            0,
            0.14,
        )
        self.en(0.41)
        self.play(FadeOut(llaves, signos), run_time=0.38)
        self.play(TransformFromCopy(ini, cuadrado), run_time=1.45)

        self.voz("b")
        desarrollo = pos(
            mat(
                "6",
                "+",
                r"2\sqrt{3+u}\sqrt{3-u}",
                r"\le",
                "u^2",
                f=49,
                cols={0: MENTA, 2: AZUL, 4: ORO},
            ),
            0,
            -1.23,
        )
        sumandos = pos(mat("(3+u)", "+", "(3-u)", f=47, cols={0: AZUL, 2: MENTA}), 0, -1.23)
        self.play(Write(sumandos), run_time=1.1)
        self.en(0.27)
        self.play(ReplacementTransform(sumandos, desarrollo[0]), run_time=0.85)
        self.en(0.50)
        self.play(Write(desarrollo[1:3]), run_time=1.34)
        self.en(0.77)
        self.play(Write(desarrollo[3:]), run_time=0.7)
        self.add(desarrollo)

        self.voz("c")
        producto = pos(
            mat(
                "6",
                "+",
                r"2\sqrt{(3+u)(3-u)}",
                r"\le",
                "u^2",
                f=48,
                cols={0: MENTA, 2: AZUL, 4: ORO},
            ),
            0,
            0.09,
        )
        self.play(FadeOut(ini, cuadrado), desarrollo.animate.set_y(1.43), run_time=0.83)
        self.play(TransformFromCopy(desarrollo, producto), run_time=1.04)
        identidad = pos(
            mat("(3+u)(3-u)", "=", r"3^2-u^2", "=", "9-u^2", f=41, cols={0: AZUL, 4: MENTA}),
            0,
            -1.34,
        )
        self.en(0.40)
        self.play(Write(identidad[:3]), run_time=1.31)
        self.en(0.70)
        self.play(Write(identidad[3:]), run_time=0.82)
        reducido = pos(
            mat("6", "+", r"2\sqrt{9-u^2}", r"\le", "u^2", f=48, cols={0: MENTA, 2: AZUL, 4: ORO}),
            0,
            0.09,
        )
        self.play(ReplacementTransform(producto, reducido), run_time=0.78)

        self.voz("d")
        paso = pos(mat(r"2\sqrt{9-u^2}", r"\le", "u^2-6", f=53, cols={0: AZUL, 2: ORO}), 0, 0.11)
        self.play(FadeOut(desarrollo, identidad), reducido.animate.set_y(1.43), run_time=0.75)
        derecha = sub(paso[2], ORO)
        self.play(TransformFromCopy(reducido, paso), run_time=1.03)
        pregunta = pos(txt("¿Qué signo tiene el miembro derecho?", 28, GRIS), 0, -1.43)
        self.en(0.58)
        self.play(entra(pregunta), Create(derecha), run_time=0.78)

        self.voz("e")
        cero = mat(r"0\le", f=51, c=AZUL).next_to(paso[0], LEFT, buff=0.19)
        self.play(FadeOut(pregunta), Write(cero), run_time=0.89)
        self.en(0.25)
        conclusion = pos(
            mat(
                r"0\le u^2-6",
                r"\quad\Longleftrightarrow\quad",
                r"u^2\ge 6",
                f=47,
                cols={1: EJE, 2: ORO},
            ),
            0,
            -1.48,
        )
        self.play(Write(conclusion[0]), run_time=0.99)
        self.en(0.59)
        self.play(Write(conclusion[1:]), run_time=1.11)
        self.en(0.82)
        self.play(Create(foco(conclusion[2], ORO)), run_time=0.6)
        # Un contraejemplo pone a prueba el orden cuando uno de los números es negativo.
        self.voz("f")
        guardada = pos(mat(r"2\sqrt{9-u^2}", r"\le", "u^2-6",
                              r"\quad\Longrightarrow\quad", "u^2", r"\ge 6", f=44,
                              cols={0:AZUL,2:ORO,3:GRIS,4:ORO,5:ORO}),0,1.39)
        anteriores = Group(*(z for z in self.mobjects if z not in self.fijos+[self.titulo]))
        self.play(FadeOut(anteriores), FadeIn(guardada), run_time=.86)
        linea = regla(-6.05,6.05,.70)
        consejo = izq(nota("PARA REPASAR",20,ORO),-5.87,.09)
        tema = izq(txt("El orden al elevar al cuadrado",26,PAPEL,weight=MEDIUM),-5.87,-.52)
        self.en(.33)
        self.play(Create(linea),entra(consejo),run_time=.55)
        self.play(entra(tema),run_time=.61)
        self.voz("g")
        comparacion = pos(mat("-3","<","2",f=48,cols={0:ROSA,2:MENTA}),3.52,-.21)
        self.en(.15)
        self.play(Write(comparacion), run_time=1.21)
        duda = pos(mat("(-3)^2",r"\quad ? \quad","2^2",f=47,
                       cols={0:ROSA,1:ORO,2:MENTA}),3.52,-1.69)
        self.en(.58)
        self.play(TransformFromCopy(comparacion[0],duda[0]),TransformFromCopy(comparacion[2],duda[2]),
                  Write(duda[1]),run_time=1.24)
        self.voz("h")
        orden = pos(mat("9",">","4",f=50,cols={0:ROSA,1:ORO,2:MENTA}),3.52,-1.69)
        self.play(ReplacementTransform(duda,orden),run_time=1.06)
        self.en(.38)
        explicacion = izq(mat(r"0\le a\le b\quad\Longrightarrow\quad a^2\le b^2",f=36,c=MENTA),
                          -5.87,-1.69)
        self.play(Write(explicacion),run_time=1.19)
        self.en(.70)
        self.play(Create(foco(guardada[4:],ORO,.14)),run_time=.92)
        self.cerrar(1.22)


class P12(Pizarra):
    def construct(self):
        self.abrir("Una solución aparente")
        self.voz("a")
        desigual = pos(
            mat(r"2\sqrt{9-u^2}", r"\le", "u^2-6", f=44, cols={0: AZUL, 2: ORO}), -2.55, 1.44
        )
        requisito = pos(mat(r"u^2\ge 6", f=41, c=ORO), 3.19, 1.44)
        self.play(entra(desigual), entra(requisito), run_time=0.58)
        segundo = pos(mat(r"4(9-u^2)", r"\le", r"(u^2-6)^2", f=46, cols={0: AZUL, 2: ORO}), 0, 0.27)
        self.en(0.18)
        self.play(TransformFromCopy(desigual, segundo), run_time=1.33)
        limites = pos(mat(r"6\le", "u^2", r"\le9", f=43, c=ORO), 3.19, 1.44)
        self.en(0.60)
        self.play(ReplacementTransform(requisito, limites), run_time=1.08)
        self.play(Create(foco(limites, ORO, 0.15)), run_time=0.56)

        self.voz("b")
        desarrollo = pos(
            mat(
                "36",
                "-4u^2",
                r"\le",
                "u^4",
                "-12u^2",
                "+36",
                f=43,
                cols={0: AZUL, 1: AZUL, 3: ORO, 4: ORO, 5: ORO},
            ),
            0,
            -0.80,
        )
        self.play(TransformFromCopy(segundo, desarrollo), run_time=1.52)
        cancelacion = VGroup(tachar(desarrollo[0]), tachar(desarrollo[5]))
        self.en(0.30)
        self.play(Create(cancelacion), run_time=0.62)
        junto = pos(mat("u^4", "-8u^2", r"\ge", "0", f=45), 0, -1.98)
        self.en(0.52)
        self.play(Write(junto), run_time=1.23)
        producto = pos(mat("u^2", "(u^2-8)", r"\ge", "0", f=49, cols={0: AZUL, 1: MENTA}), 0, -1.98)
        self.en(0.79)
        self.play(ReplacementTransform(junto, producto), run_time=1.05)
        self.voz("c")
        self.play(
            FadeOut(desigual, segundo, desarrollo, cancelacion),
            producto.animate.move_to(coord(-2.55, 1.44)),
            run_time=0.91,
        )
        candidato = pos(
            mat(
                r"u=0", r"\quad\Longrightarrow\quad", r"0\cdot(-8)=0", f=43, cols={0: ROSA, 1: EJE}
            ),
            0,
            0.13,
        )
        self.en(0.19)
        self.play(Write(candidato), run_time=1.43)
        pregunta = pos(txt("¿Podemos aceptar este valor?", 30, ROSA), 0, -1.34)
        self.en(0.63)
        self.play(entra(pregunta), run_time=0.67)

        self.voz("d")
        vuelta = pos(
            mat(r"u=0", r"\quad\Longrightarrow\quad", "x=2", f=44, cols={0: ROSA, 1: EJE, 2: ROSA}),
            0,
            0.13,
        )
        self.play(FadeOut(pregunta), ReplacementTransform(candidato, vuelta), run_time=1.07)
        prueba = pos(
            mat(
                r"\sqrt{2+1}",
                "+",
                r"\sqrt{5-2}",
                r"\le",
                "|2-2|",
                f=45,
                cols={0: AZUL, 2: MENTA, 4: ORO},
            ),
            0,
            -1.24,
        )
        self.en(0.27)
        self.play(Write(prueba), run_time=1.24)
        absurdo = pos(mat(r"2\sqrt 3", r"\not\le", "0", f=55, cols={1: ROSA}), 0, -1.24)
        self.en(0.57)
        self.play(ReplacementTransform(prueba, absurdo), run_time=0.88)
        self.play(Create(tachar(vuelta[0])), run_time=0.52)

        self.voz("e")
        resto = [
            o
            for o in self.mobjects
            if o.get_center()[1] < 0.75 and o not in self.fijos + [self.titulo]
        ]
        self.play(FadeOut(Group(*resto)), run_time=0.54)
        positivo = pos(mat(r"u^2\ge 6", ">", "0", f=40, c=ORO), 3.19, 0.30)
        self.play(TransformFromCopy(limites, positivo), run_time=0.92)
        self.en(0.31)
        self.play(Create(sub(producto[0], AZUL)), run_time=0.53)
        dividir = pos(
            mat(
                r"u^2-8\ge0", r"\;\Longleftrightarrow\;", r"u^2\ge8", f=41, cols={1: EJE, 2: MENTA}
            ),
            -2.55,
            0.30,
        )
        self.en(0.41)
        self.play(Write(dividir), run_time=1.31)
        resultado = pos(mat(r"8\le u^2\le9", f=56, c=MENTA), 0, -1.39)
        self.en(0.68)
        self.play(TransformFromCopy(VGroup(dividir[2], limites), resultado), run_time=1.13)
        self.play(Create(foco(resultado)), run_time=0.56)
        self.cerrar(1.25)


class P13(Pizarra):
    def construct(self):
        self.abrir("Dos intervalos junto a los extremos")
        self.voz("a")
        cuadrado = pos(
            mat("8", r"\le", "u^2", r"\le", "9", f=53, cols={0: MENTA, 2: ORO, 4: MENTA}), 0, 1.41
        )
        self.play(entra(cuadrado), run_time=0.61)
        rad = pos(
            mat(
                r"\sqrt 8",
                r"\le",
                r"\sqrt{u^2}",
                r"\le",
                r"\sqrt 9",
                f=48,
                cols={0: MENTA, 2: ORO, 4: MENTA},
            ),
            0,
            0.06,
        )
        self.play(TransformFromCopy(cuadrado, rad), run_time=1.06)
        modulo = pos(
            mat(r"2\sqrt2", r"\le", "|u|", r"\le", "3", f=50, cols={0: MENTA, 2: ORO, 4: MENTA}),
            0,
            0.06,
        )
        self.en(0.48)
        self.play(ReplacementTransform(rad, modulo), run_time=1.14)

        self.voz("b")
        self.rastro(modulo[2], ORO, 1.04)
        diferencia = pos(mat("u=x-2", f=43, c=ORO), 0, -1.22)
        self.play(Write(diferencia), run_time=0.85)
        distancias = pos(
            mat(r"2\sqrt2", r"\le", "|x-2|", r"\le", "3", f=48, cols={0: MENTA, 2: ORO, 4: MENTA}),
            0,
            1.41,
        )
        self.en(0.51)
        self.play(FadeOut(cuadrado), run_time=0.37)
        self.play(ReplacementTransform(modulo, distancias), FadeOut(diferencia), run_time=1.09)

        self.voz("c")
        h = 0.05
        escala = 1.65

        # Las distancias se representan a escala. Los rótulos alternan arriba y abajo.
        def punto(d):
            return coord(d * escala, h)

        eje = ejes(-6.05, 6.05, h)
        centro = Dot(punto(0), radius=0.075, color=ORO)
        dos = pos(mat("2", f=35, c=ORO), 0, h - 0.42)
        ticks = VGroup(*[raya(punto(i), 0.085, EJE) for i in (-2, -1, 1, 2)])
        self.play(Create(eje), FadeIn(ticks), FadeIn(centro), Write(dos), run_time=1.00)
        self.en(0.23)
        self.resaltar(dos, ORO)
        d = 2 * np.sqrt(2)

        def medir(signo, interior, exterior):
            p, q = punto(signo * d), punto(signo * 3)
            flecha = Arrow(punto(0), p, color=ORO, buff=0.09, tip_length=0.15, stroke_width=4)
            segmento = Line(p, q, color=MENTA, stroke_width=8)
            dentro = Dot(p, color=MENTA, radius=0.080)
            fuera = Dot(q, color=MENTA, radius=0.080)
            lab = pos(mat(interior, f=34, c=MENTA), p[0], h + 0.52)
            borde = pos(mat(exterior, f=35, c=MENTA), q[0], h - 0.43)
            self.play(GrowArrow(flecha), run_time=0.72)
            self.play(FadeOut(flecha), FadeIn(dentro), Write(lab), run_time=0.55)
            self.play(Create(segmento), FadeIn(fuera), Write(borde), run_time=0.61)
            return VGroup(dentro, fuera)

        self.en(0.43)
        izquierda = medir(-1, r"2-2\sqrt2", "-1")
        self.en(0.73)
        derecha = medir(1, r"2+2\sqrt2", "5")

        self.voz("d")
        resultado = pos(
            mat(
                r"\left[-1,\,2-2\sqrt2\right]",
                r"\ \cup\ ",
                r"\left[2+2\sqrt2,\,5\right]",
                f=45,
                cols={0: MENTA, 2: MENTA},
            ),
            0,
            -1.37,
        )
        self.play(Write(resultado[0]), run_time=1.06)
        self.en(0.22)
        self.play(Write(resultado[1:]), run_time=1.28)
        self.en(0.62)
        self.play(
            *[Indicate(z, color=ORO, scale_factor=1.7) for z in (*izquierda, *derecha)],
            run_time=1.03,
        )
        self.play(Create(foco(resultado, MENTA, 0.14)), run_time=0.61)

        self.voz("e")
        prueba = pos(
            mat(
                r"x=-1\ \text{o}\ x=5",
                r"\quad\Longrightarrow\quad",
                r"\sqrt 6",
                "<",
                "3",
                f=38,
                cols={0: GRIS, 1: EJE, 2: MENTA},
            ),
            0,
            -2.42,
        )
        self.play(
            Write(prueba[0]),
            Indicate(izquierda[1], scale_factor=1.6, color=ORO),
            Indicate(derecha[1], scale_factor=1.6, color=ORO),
            run_time=1.03,
        )
        self.en(0.45)
        self.play(Write(prueba[1:3]), run_time=1.03)
        self.en(0.75)
        self.play(Write(prueba[3:]), run_time=0.68)
        self.cerrar(1.65)
