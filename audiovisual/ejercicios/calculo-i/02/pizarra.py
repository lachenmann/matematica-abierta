"""Cálculo I. Tres inecuaciones con valores absolutos y radicales.
Ejecutar desde este directorio con Manim Community 0.19.2.
"""

from manim import *
import json
import os
import wave
from pathlib import Path

FICHA = json.loads(Path(__file__).with_name("episodio.json").read_text(encoding="utf-8"))
TOTAL = len(FICHA["escenas"])
FONDO = "#0B1725"
PAPEL = "#F7F4E9"
GRIS = "#AABFD2"
EJE = "#65839D"
TRAZO = "#2A4056"
MENTA = "#69E6C3"
ORO = "#FFD078"
AZUL = "#90BDFF"
ROSA = "#FF927D"
config.background_color = FONDO
VISTA = os.getenv("MUESTRAS") == "1"


def txt(s, fs=30, c=PAPEL, font="DM Sans", weight=NORMAL):
    return Text(s, font=font, font_size=fs, color=c, weight=weight, disable_ligatures=True)


def nota(s, fs=21, c=GRIS):
    return txt(s, fs, c, "DM Mono")


def mat(*s, f=48, c=PAPEL, cols=None):
    z = MathTex(*s, font_size=f, color=c)
    if cols:
        for k, color in cols.items():
            z[k].set_color(color)
    return z


def coord(x, y):
    return x * RIGHT + y * UP


def pos(m, x, y):
    return m.move_to(coord(x, y))


def izq(m, x, y):
    return pos(m, x + m.width / 2, y)


def regla(x1, x2, y, c=TRAZO, w=2):
    return Line(coord(x1, y), coord(x2, y), color=c, stroke_width=w)


def foco(z, c=MENTA, pad=0.16):
    return SurroundingRectangle(z, color=c, stroke_width=2.3, buff=pad, corner_radius=0.105)


def sub(z, c=MENTA):
    return Underline(z, color=c, buff=0.115, stroke_width=3.5)


def tachar(z, c=ROSA):
    return Line(
        z.get_corner(DL) - 0.055 * RIGHT - 0.025 * UP,
        z.get_corner(UR) + 0.055 * RIGHT + 0.025 * UP,
        color=c,
        stroke_width=4,
    )


def entra(z):
    return FadeIn(z, shift=UP * 0.09)


def guion(k):
    with wave.open("audio/" + k + ".wav", "rb") as h:
        return h.getnframes() / h.getframerate()


def emblema_ma():
    """Logotipo de la bóveda con su negro integrado en el fondo de la pizarra."""
    ruta = Path(__file__).resolve().parents[2] / "recursos" / "logo-a-cuadrado.png"
    logo = ImageMobject(str(ruta))
    rgba = logo.get_pixel_array()
    # El PNG de origen tiene fondo negro opaco. Se preserva el dibujo azul.
    fondo = np.array([int(FONDO[i : i + 2], 16) for i in (1, 3, 5)], dtype=np.float32)
    rgb = rgba[:, :, :3].astype(np.float32)
    peso = np.clip((rgb[:, :, 2:3] - 12.0) / 239, 0.0, 1.0)
    integrado = rgb + (1 - peso) * fondo
    rgba[:, :, :3] = np.clip(np.where(peso > 0, integrado, fondo), 0, 255).astype(np.uint8)
    logo.set_resampling_algorithm(RESAMPLING_ALGORITHMS["lanczos"])
    logo.height = 0.70
    return pos(logo, -6.046, 3.49)


class Pizarra(Scene):
    """Sincroniza cada locución con la animación dentro de su escena."""

    def setup(self):
        self.n = int(self.__class__.__name__[1:])
        self.pista = {}
        self.fin = 0
        self.i = 0
        self.fijos = []
        self.parte = FICHA["escenas"][self.__class__.__name__]["parte"]
        l = emblema_ma()
        v = Line(coord(-5.68, 3.32), coord(-5.68, 3.65), color=EJE, stroke_width=1.6)
        h = izq(nota(FICHA["rotulo"], 19, PAPEL), -5.41, 3.485)
        p = nota(self.parte, 19, MENTA).move_to(coord(2.77, 3.485))
        marcas = VGroup(
            *[
                regla(4.47 + i * 0.14, 4.555 + i * 0.14, 3.485, MENTA if i < self.n else EJE, 4.0)
                for i in range(TOTAL)
            ]
        )
        self.cabecera = Group(l, v, h, p, marcas, regla(-6.42, 6.42, 3.065))
        self.fijos = [self.cabecera]
        self.add(self.cabecera)
        if VISTA:
            Path("muestras").mkdir(exist_ok=True)

    def play(self, *anim, **kwargs):
        # Las pausas se miden aparte. Solo se prolonga el trazo y el desplazamiento.
        if anim and not isinstance(anim[0], Wait) and "run_time" in kwargs:
            kwargs["run_time"] *= FICHA.get("duracion_animaciones", 1)
        super().play(*anim, **kwargs)
        if VISTA and not isinstance(anim[0], Wait):
            self.i += 1
            self.renderer.update_frame(self, ignore_skipping=True)
            self.renderer.camera.get_image().save(f"muestras/P{self.n:02d}_{self.i:02d}.png")
            for m in self.mobjects:
                if m.width and (
                    m.get_left()[0] < -6.95
                    or m.get_right()[0] > 6.95
                    or m.get_top()[1] > 3.96
                    or m.get_bottom()[1] < -3.95
                ):
                    print("FUERA", self.n, self.i, str(m)[:140], m.get_center(), m.width, m.height)

    def abrir(self, s):
        self.titulo = izq(txt(s, 37, PAPEL, "Lora", MEDIUM), -6.4, 2.48)
        self.play(entra(self.titulo), run_time=0.53)

    def hasta(self, t):
        d = t - self.time
        if d > 1 / config.frame_rate:
            self.wait(d)

    def voz(self, letra, pausa=0.57):
        # El tiempo entre una pregunta y la respuesta permite anticipar el paso siguiente.
        k = f"{self.n:02d}" + letra
        pausa = FICHA.get("pausas", {}).get(k, pausa)
        self.hasta(self.fin + pausa if self.pista else 0.54)
        self.inicio = self.time
        self.largo = guion(k)
        self.corte, self.espera = FICHA.get("silencios_internos", {}).get(k, (self.largo, 0))
        self.fin = self.inicio + self.largo
        self.pista[k] = {"inicio": round(self.inicio, 5), "duracion": round(self.largo, 6)}

    def en(self, t):
        # Las marcas relativas de las animaciones siguen la voz original.
        # Los silencios están incorporados en los FLAC y no se vuelven a sumar al WAV.
        local = (self.largo - self.espera) * t
        self.hasta(self.inicio + local + (self.espera if local >= self.corte else 0))

    def cerrar(self, extra=0.87):
        extra = FICHA.get("lectura_final", {}).get(self.__class__.__name__, extra)
        self.hasta(max(self.fin, self.time) + extra)
        objetos = [o for o in self.mobjects if o not in self.fijos]
        if self.n == TOTAL:
            objetos += self.fijos
        self.play(FadeOut(Group(*objetos)), run_time=0.48 if self.n < TOTAL else 0.95)
        self.wait(0.13 if self.n < TOTAL else 0.52)
        if not VISTA:
            Path("media/marcas").mkdir(parents=True, exist_ok=True)
            Path(f"media/marcas/P{self.n:02d}.json").write_text(
                json.dumps(self.pista, indent=2) + "\n", encoding="utf-8"
            )

    def rastro(self, z, c=MENTA, dt=1.25):
        self.play(ShowPassingFlash(foco(z, c), time_width=1.2), run_time=dt)

    def resaltar(self, z, c=ORO):
        self.play(Indicate(z, scale_factor=1.07, color=c), run_time=1.22)


def anillo(p, color=MENTA, r=0.125):
    return Circle(r, color=color, stroke_width=4, fill_color=FONDO, fill_opacity=1).move_to(p)


def ejes(x1, x2, y, col=EJE):
    return DoubleArrow(coord(x1, y), coord(x2, y), buff=0, color=col, stroke_width=3, tip_length=0.15)


def raya(p, h=0.10, c=GRIS):
    return Line(p + DOWN * h, p + UP * h, stroke_width=2.3, color=c)
