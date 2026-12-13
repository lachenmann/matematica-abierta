"""Apertura y cierre del segundo episodio de ejercicios de Cálculo I."""

from pizarra import *


class P01(Pizarra):
    def construct(self):
        # Dar los datos antes de formular la pregunta. Cada inecuación se lee por sí sola.
        titulo = izq(txt("¿Dónde es solución", 37, PAPEL, "Lora", MEDIUM), -6.40, 2.48)
        valor = mat("x=-2", f=51, c=ORO).next_to(titulo, RIGHT, buff=.19)
        cierre = txt("?", 37, PAPEL, "Lora", MEDIUM).next_to(valor, RIGHT, buff=.08)
        iz = pos(nota("INECUACIÓN ORIGINAL", 22, AZUL), -3.21, 1.37)
        de = pos(nota("FRACCIÓN SIMPLIFICADA", 22, MENTA), 3.21, 1.37)
        original = pos(mat(r"\left|\frac{x^2-x-6}{x^2-4}\right|\le 2", f=65), -3.21, .09)
        otra = pos(mat(r"\left|\frac{x-3}{x-2}\right|\le 2", f=65), 3.21, .09)
        eje = Line(coord(0,1.57), coord(0,-.93), color=TRAZO, stroke_width=2.4)
        self.add(titulo, valor, cierre, iz, de, original, otra, eje)
        self.voz("a")
        self.en(.11)
        self.resaltar(valor, ORO)
        self.en(.34)
        opciones = pos(txt("¿En ambas, en una sola o en ninguna?", 31, PAPEL, weight=MEDIUM), 0, -1.51)
        self.play(entra(opciones), run_time=.68)
        self.en(.55)
        self.play(
            ShowPassingFlash(foco(original, AZUL, .18), time_width=1.30),
            ShowPassingFlash(foco(otra, MENTA, .18), time_width=1.30),
            run_time=1.05,
        )
        pista = pos(txt("Considera cada inecuación en su propio dominio.", 24, GRIS), 0, -2.26)
        self.en(.88)
        self.play(entra(pista), run_time=.60)
        self.voz("b")
        t = izq(txt("Tres inecuaciones difíciles", 37, PAPEL, "Lora", MEDIUM), -6.40, 2.48)
        self.play(FadeOut(titulo, valor, cierre, iz, de, original, otra, eje, opciones, pista),
                  entra(t), run_time=.78)
        filas = [
            ("01", "El dominio", r"\left|\frac{x^2-x-6}{x^2-4}\right|\le 2", ORO, 1.27, 44),
            ("02", "La simetría", r"\left|\frac{x-1}{x+1}\right|+\left|\frac{x+1}{x-1}\right|\le\frac52", MENTA, -.45, 41),
            ("03", "El signo", r"\sqrt{x+1}+\sqrt{5-x}\le |x-2|", AZUL, -2.08, 42)
        ]
        for i, (n, frase, tex, color, y, tam) in enumerate(filas):
            if i:
                self.voz("cd"[i-1])
                self.play(Create(regla(-6.1, 6.1, [.395,-1.31][i-1])), run_time=.44)
            else:
                self.en(.34)
            numero = izq(nota(n, 22, color), -5.87, y)
            tema = izq(txt(frase, 30, color, weight=MEDIUM), -4.94, y)
            formula = pos(mat(tex, f=tam), 2.03, y)
            self.play(entra(numero), entra(tema), run_time=.53)
            self.play(Write(formula), run_time=1.45)
            if i != 1:
                self.en(.77)
                self.rastro(formula, color, .99)
        self.cerrar(1.55)


class P14(Pizarra):
    def construct(self):
        self.abrir("¿Podemos recorrer el camino de vuelta?")
        filas = [
            ("01", "Conservar el dominio", r"-2", r"\notin", r"D", ORO),
            ("02", "Usar la simetría", r"x\in S", r"\iff", r"-x\in S", MENTA),
            ("03", "Comprobar el signo", r"2\sqrt{9-u^2}\le u^2-6", r"\Rightarrow", r"u^2-6\ge 0", AZUL)
        ]
        for j, (n, idea, a, rel, b, c) in enumerate(filas):
            self.voz("abc"[j])
            y = 1.46 - 1.12*j
            iz = izq(nota(n, 21, c), -6.02, y)
            titulo = izq(txt(idea, 27, PAPEL, weight=MEDIUM), -5.19, y)
            formula = pos(mat(a, rel, b, f=(41 if j!=2 else 34), cols={1: c}), 2.61, y)
            if j:
                self.play(Create(regla(-6.13,6.13,y+.57)),run_time=.51)
            self.play(entra(iz), entra(titulo), run_time=.62)
            self.en(.20)
            self.play(Write(formula[0]), run_time=1.01)
            self.en(.53)
            self.play(Write(formula[1:]), run_time=.92)
            self.en(.75)
            self.rastro(formula, c, 1.03)
        self.voz("d", 1.1)
        condicion = mat("A", r"\Longrightarrow", "B", f=46, cols={1:GRIS})
        ida = pos(condicion, 0, -2.22)
        vuelta = pos(mat("A", r"\Longleftrightarrow", "B", f=46, cols={1:ORO}), 0, -2.22)
        self.play(Write(ida), run_time=1.04)
        self.en(.34)
        self.play(ReplacementTransform(ida, vuelta), run_time=1.15)
        self.en(.62)
        q1 = txt("¿", 37, ORO, "Lora").next_to(vuelta, LEFT, .24)
        q2 = txt("?", 37, ORO, "Lora").next_to(vuelta, RIGHT, .24)
        self.play(entra(q1), entra(q2), run_time=.56)
        self.cerrar(2.9)
