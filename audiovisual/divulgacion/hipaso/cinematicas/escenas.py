"""Cinemáticas de Hipaso · Matemática Abierta.

Las funciones de dibujo y sus tiempos proceden de la producción.
La selección por índice del montaje ampliado es una adaptación de archivo.
"""
from __future__ import annotations

import argparse
import json
import random
from functools import lru_cache
from math import cos, pi, sin, sqrt, tau
from pathlib import Path

import cairo as cr
import numpy as np

ROOT = Path(__file__).resolve().parent
PLAN = json.loads((ROOT / "plan.json").read_text(encoding="utf-8"))
CEL = ROOT / "cel"
EXTRA = ROOT / "insertos"


# Dibujo, textura, movimiento de cámara y transiciones.
W = 1920
H = 1080
FPS = 24
P = '#F7F2E7'
I = '#163F41'
A = '#AA5828'
G = '#68775E'
T = '#18786F'
D = '#0B222D'
C = '#F3D294'
WHT = '#fffdf5'
PALE = '#C2DDD1'
B = '#E3DDD0'
X = '#ACDADB'


def clamp(p):
    return max(0, min(1, p))


def s(t, a, b):
    u = clamp((t - a) / (b - a))
    return u * u * (3 - 2 * u)


def interp(a, b, r):
    return a + (b - a) * r


def ease(t):
    return t * (0.65 + 0.35 * t * (3 - 2 * t))


@lru_cache(None)
def col(c):
    return tuple((int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)))


def ink(c, a=1):
    ct.set_source_rgba(*col(c), clamp(a))


def rect(x, y, w, h, c, a=1):
    ink(c, a)
    ct.rectangle(x, y, w, h)
    ct.fill()


def bg(c=P, a=1):
    ink(c, a)
    ct.paint()


def grad(x, y, u, v, colors):
    q = cr.LinearGradient(x, y, u, v)
    for p, c, o in colors:
        q.add_color_stop_rgba(p, *col(c), o)
    ct.set_source(q)
    ct.paint()


def dot(x, y, r, c, a=1):
    ink(c, a)
    ct.arc(x, y, r, 0, tau)
    ct.fill()


def line(x1, y1, x2, y2, c=I, width=3, progress=1, a=1, dash=()):
    if progress <= 0 or a <= 0:
        return
    ink(c, a)
    ct.set_line_width(width)
    ct.set_line_cap(cr.LINE_CAP_ROUND)
    ct.set_dash(dash)
    ct.move_to(x1, y1)
    ct.line_to(interp(x1, x2, clamp(progress)), interp(y1, y2, clamp(progress)))
    ct.stroke()
    ct.set_dash(())


def path(pts, c=I, width=3, p=1, a=1):
    n = len(pts) - 1
    for i in range(n):
        line(*pts[i], *pts[i + 1], c, width, p * n - i, a)


def font(name, size, style):
    ct.select_font_face(name, cr.FONT_SLANT_ITALIC if 'i' in style else cr.FONT_SLANT_NORMAL, cr.FONT_WEIGHT_BOLD if 'b' in style else cr.FONT_WEIGHT_NORMAL)
    ct.set_font_size(size)


def tx(st, x, y, size=58, c=I, align='left', style='', a=1, face='Lora', maxw=None, space=0):
    if a <= 0:
        return 0
    ct.save()
    font(face, size, style)
    adv = ct.text_extents(st).x_advance if not space else sum((ct.text_extents(ch).x_advance for ch in st)) + space * (len(st) - 1)
    if maxw and adv > maxw:
        sc = maxw / adv
        ct.translate(x, y)
        ct.scale(sc, sc)
        x = y = 0
    start = x - adv * {'left': 0, 'c': 0.5, 'r': 1}[align]
    ink(c, a)
    ct.move_to(start, y)
    if space:
        for ch in st:
            ct.show_text(ch)
            ct.rel_move_to(space, 0)
    else:
        ct.show_text(st)
    ct.restore()
    return adv


def label(st, x, y, a=1, c=T, size=30, align='left', space=2):
    return tx(st.upper(), x, y, size, c, align, 'b', a, 'Inter', space=space)


def mid(st, y, size=62, c=I, a=1, style='', x=960, maxw=1620, face='Lora'):
    return tx(st, x, y, size, c, 'c', style, a, face, maxw=maxw)


def head(num, title, cap, night=False):
    tc = WHT if night else I
    label(f'{num:02}  /  ' + cap, 122, 118, 1, X if night else T, 32)
    tx(title, 122, 215, 68, tc, maxw=1670)
    line(122, 263, 1798, 263, PALE if night else G, 1.8, a=0.4)


def foot(txt, night=False):
    tx(txt, 122, 1000, 30, PALE if night else G, face='Inter', maxw=1680)


def sea():
    bg(D)
    grad(80, 100, 1720, 1100, [(0, T, 0.19), (0.75, D, 0), (1, '#03121E', 0.65)])


@lru_cache(8)
def pic(key):
    folder = EXTRA if key.startswith(('A', 'B')) or key.isdigit() else CEL
    target = folder / (key + '.png')
    if not target.is_file():
        raise FileNotFoundError('Falta el recurso local ' + str(target))
    return cr.ImageSurface.create_from_png(str(target))


def place(key, x, y, w, h=None, a=1, anchor=(0.5, 0.5), z=1, al=(0.5, 0.5)):
    if a < 0.001:
        return
    img = pic(key)
    iw = img.get_width()
    ih = img.get_height()
    h = h or w * ih / iw
    m = max(w / iw, h / ih) * z
    ct.save()
    ct.rectangle(x, y, w, h)
    ct.clip()
    left = min(0, max(w - iw * m, w * al[0] - iw * m * anchor[0]))
    top = min(0, max(h - ih * m, h * al[1] - ih * m * anchor[1]))
    ct.translate(x + left, y + top)
    ct.scale(m, m)
    ct.set_source_surface(img, 0, 0)
    ct.get_source().set_extend(cr.EXTEND_PAD)
    ct.get_source().set_filter(cr.FILTER_BILINEAR)
    ct.paint_with_alpha(clamp(a))
    ct.restore()


def full(key, p, za=1.01, zb=1.12, x=0.5, y=0.5, xe=None, ye=None):
    q = ease(p)
    place(key, 0, 0, W, H, 1, (interp(x, x if xe == None else xe, q), interp(y, y if ye == None else ye, q)), interp(za, zb, q))


def square(x, y, b, p=1, q=1, c=I, ac=A, w=7, rot=0):
    ct.save()
    ct.translate(x, y)
    ct.rotate(rot)
    path([(0, 0), (b, 0), (b, b), (0, b), (0, 0)], c, w, p)
    line(0, b, b, 0, ac, w, q)
    ct.restore()


def pen(x, y, w, z=1, c=A, a=1):
    if z <= 0:
        return
    for k in range(3):
        ct.set_line_cap(cr.LINE_CAP_ROUND)
        ink(c, a * (0.65 if k == 0 else 0.22))
        ct.set_line_width((4, 6, 2)[k])
        ct.move_to(x + k * 3, y + k * 3)
        ct.curve_to(x + w * z * 0.4, y - 4 + k, x + w * z * 0.68, y + 2 * k, x + w * z, y + 3 * k - 3)
        ct.stroke()


def low(t, title, detail='', x=120, dy=0):
    if t <= 0:
        return
    grad(0, 648 + dy, 0, 1100 + dy, [(0, '#252f28', 0), (0.64, '#252f28', 0.69 * t), (1, '#182524', 0.89 * t)])
    tx(title, x, 892 + dy, 74, WHT, style='i', a=t, maxw=1620)
    if detail:
        tx(detail, x, 962 + dy, 34, '#FBE4B9', a=t, face='Inter', maxw=1700)
rng = random.Random(115)
seed = [(rng.random(), rng.random(), rng.random(), rng.random(), rng.random()) for i in range(240)]


def birds(t, xx=240, yy=280, n=6, scale=1):
    for i in range(n):
        u, v, g, r, j = seed[i + 4]
        x = xx + u * 290 + t * (42 + r * 33)
        y = yy + v * 114 + 14 * sin(0.75 * t + g * 9) - 3 * t
        flap = sin(t * (4 + r * 2) + r * 15)
        ct.save()
        ct.translate(x, y)
        ct.rotate(0.15 * sin(t * 0.7 + u * 6))
        ct.scale(scale * (0.5 + j * 0.6), scale * (0.5 + j * 0.6))
        ink('#514D39', 0.63)
        ct.move_to(-25, flap * 9 - 3)
        ct.curve_to(-12, -8, -7, -4, 0, 1)
        ct.curve_to(5, -7, 15, -10, 23, flap * 10 - 5)
        ct.curve_to(7, -5, 6, 1, 0, 4)
        ct.curve_to(-6, 0, -7, -5, -25, flap * 9 - 3)
        ct.fill()
        ct.restore()


def dust(t, a=0.55):
    for u, v, w, g, j in seed[:55]:
        dot((u * 1940 + t * (5 + g * 5)) % 1940 - 10, (v * 1110 - 2 * t + sin(w * 10 + t * 0.7) * 12) % 1110 - 14, 1.1 + g * 3, '#fff6d8', (0.5 + 0.5 * sin(t * (0.6 + rnd(w)) + g * 25)) * 0.57 * a)


def rnd(w):
    return 0.8 * w


def glint(t, start=760, finish=1110, x1=0, x2=1920, alpha=0.73):
    ct.set_line_cap(cr.LINE_CAP_ROUND)
    for u, v, w, g, j in seed[:154]:
        z = sin(t * (1 + 3 * w) + u * 200)
        if z <= -0.3:
            continue
        x = interp(x1, x2, u) + 22 * sin(t * 1.4 + v * 56)
        y = interp(start, finish, v * v) + v * 10 * sin(t * 2.1 - u * 30)
        line(x, y, x + 5 + (56 * v + 6) * g * (0.68 + z * 0.33), y - 1.75 * sin(t * 1.75 + g * 50), '#fff2d1', 0.7 + v * 2.35, a=alpha * (z + 0.3) * 0.57)


def splash(t):
    for i, (u, v, w, g, j) in enumerate(seed):
        q = t - j * 0.32
        if q < 0:
            continue
        x = 762 + (u - 0.5) * 418 + (u - 0.5) * 1090 * q
        y = 862 - w * 179 - (410 + v * 870) * q + 915 * q * q
        if y > 970:
            continue
        rad = 1 + g ** 2 * 6
        line(x, y, x + q * (u - 0.5) * 12, y + (0.5 + q) * (2 * q - 1) * 11, '#fff9e3' if i % 4 else '#807863', rad, a=(0.76 - g * 0.17) * (1 - s(t, 1.08, 1.69)))


def paper():
    bg(P)


def tab(x, y, w, h, sharp=False):
    for j in range(5):
        rect(x - 1 - j * 3, y + 6 - j, w + 6 + 6 * j, h + 6 + j * 3, D, 0.042)


def reveal(time, start, d=0.75):
    return s(time, start, start + d)


def write(st, t, pos, x, y, size, c=I, style='', a=1, align='left', d=0.57, face='Lora', maxw=1640):
    z = s(t, pos, pos + d)
    return tx(st, x, y + 17 * (1 - z), size, c, align, style, z * a, face, maxw)


def scene(t):
    global ct
    sh = SHOTS
    j = max([k for k, x in enumerate(sh) if t >= x[0]] or [0])

    def shot(j, t):
        global ct
        start, f, duration = sh[j]
        end = sh[j + 1][0] if j < len(sh) - 1 else limit
        t = max(start, min(t, end))
        f(t, t - start, clamp((t - start) / (end - start)))
    start, f, duration = sh[j]
    if j and duration > 0 and (t < start + duration):
        shot(j - 1, start - 0.001)
        ct.push_group()
        shot(j, t)
        paint = ct.pop_group()
        u = s(t, start, start + duration)
        if duration >= 0.8:
            bloom(None, paint, u, j)
        else:
            ct.set_source(paint)
            ct.paint_with_alpha(u)
    else:
        shot(j, t)


def show(t):
    global ct
    surf = cr.ImageSurface(cr.FORMAT_RGB24, W, H)
    ct = cr.Context(surf)
    fo = cr.FontOptions()
    fo.set_hint_style(cr.HINT_STYLE_NONE)
    fo.set_hint_metrics(cr.HINT_METRICS_OFF)
    fo.set_antialias(cr.ANTIALIAS_GRAY)
    ct.set_font_options(fo)
    scene(t)
    surf.flush()
    return surf


@lru_cache(4)
def wetfront(n):
    import cv2
    rng = np.random.default_rng(2748 + n)
    px, py = np.meshgrid(np.linspace(0, 1, 960, dtype=np.float32), np.linspace(0, 1, 540, dtype=np.float32))
    a = np.zeros_like(px)
    for f, amp in [(5, 0.067), (15, 0.038), (55, 0.015), (182, 0.008), (480, 0.004)]:
        a += cv2.resize(rng.standard_normal((f, round(1.78 * f))).astype(np.float32), (960, 540), interpolation=cv2.INTER_CUBIC) * amp
    if n % 3 == 0:
        z = 0.89 * np.hypot(0.8 * (py - 0.64), px - 0.29)
    elif n % 3 == 1:
        z = px * 0.39 + py * 0.48
    else:
        z = (1 - py) * 0.19 + np.abs(px - 0.71) * 0.86
    z = z + a
    z -= z.min()
    z /= z.max()
    return z


def bloom(start, end, d, seedval=0):
    if d <= 0:
        return
    if d >= 1:
        ct.set_source(end)
        ct.paint()
        return
    alpha = np.ascontiguousarray(np.clip((d * 1.17 - 0.05 - wetfront(seedval % 3)) * 8.5 + 0.5, 0, 1) * 255, dtype=np.uint8)
    st = cr.ImageSurface.create_for_data(alpha, cr.FORMAT_A8, 960, 540, 960)
    pm = cr.SurfacePattern(st)
    pm.set_matrix(cr.Matrix(xx=0.5, yy=0.5))
    pm.set_extend(cr.EXTEND_PAD)
    ct.set_source(end)
    ct.mask(pm)


# Planos de la versión con rostros esbozados. Tiempo de la secuencia original.
IVORY = '#FFE7BD'
OLIVE = '#514D39'
SEPIA = '#844523'
S = PLAN['secciones']


def start(n):
    return S[n - 1]['inicio']


def end(n):
    return S[n - 1]['fin']


def plate(key, za=1.03, zb=1.16, x=0.5, y=0.5, xe=None, ye=None, seaY=0, ttl='', by='', luz=0, bird=0):

    def f(t, d, p):
        full(key, p, za, zb, x, y, xe, ye)
        if seaY:
            glint(d, seaY, 1130, 0, 1860, 0.6)
        if bird:
            birds(d, *bird)
        if luz:
            dust(d, luz)
        if ttl:
            low(s(d, 0.1, 0.9) * (1 - s(p, 0.9, 1)), ttl, by)
    return f


def legend(p, night=False):
    if p <= 0:
        return
    if not night:
        ct.save()
        ct.translate(244, 95)
        ct.scale(1, 0.35)
        g = cr.RadialGradient(0, 0, 0, 0, 0, 370)
        for r, op in [(0, 0.96), (0.48, 0.84), (0.72, 0.53), (0.91, 0.1), (1, 0)]:
            g.add_color_stop_rgba(r, *col(IVORY), p * op)
        ct.set_source(g)
        ct.paint()
        ct.restore()
    line(111, 100, 167, 100, C if night else A, 4, a=p)
    label('La leyenda', 195, 113, p, WHT if night else I, 36, space=4)


def cover(t, d, p):
    full('sal', p, 1.08, 1.015, 0.49, 0.52, 0.5, 0.5)
    glint(t, 923, 1080, 0, 1880, 0.78)
    a = s(d, 0.05, 0.75)
    label('Matemática Abierta', 119, 259, a, I, 29)
    pen(119, 301, 236, s(d, 0.21, 0.87))
    write('¿Qué dice', d, 0.28, 111, 431, 101, I, d=0.74)
    write('realmente Jámblico', d, 0.54, 115, 536, 88, I, d=0.81, maxw=781)
    write('sobre Hipaso?', d, 0.86, 115, 655, 103, SEPIA, 'i', d=0.84, maxw=780)
    bg(D, 1 - s(d, 0, 0.69))
    bg(D, s(p, 0.928, 1))


def startship(t, d, p):
    full('nav0', p, 1.01, 1.12, 0.5, 0.5, 0.55, 0.51)
    glint(t, 902, 1120, 0, 1880)
    birds(d, 155, 395, 5, 0.9)
    legend(1)


def tablet(t, d, p):
    full('nav1', p, 1.04, 1.15, 0.5, 0.5, 0.52, 0.54)
    z = interp(1.04, 1.15, ease(p))
    ct.save()
    ct.translate(960, 540)
    ct.scale(z, z)
    ct.translate(-(960 + 38.4 * ease(p)), -(540 + 43.2 * ease(p)))
    r1, r2, r3, r4 = ((419, 68), (884, 103), (781, 584), (327, 518))

    def wax(x, y):
        return tuple(((interp(interp(r1[k], r2[k], x), interp(r4[k], r3[k], x), y) - [3, 4][k]) * [1920 / 1176, 1080 / 658][k] for k in (0, 1)))
    pts = [wax(i, j) for i, j in ((0.19, 0.19), (0.81, 0.19), (0.81, 0.81), (0.19, 0.81), (0.19, 0.19))]
    path(pts, '#67452F', 7, s(t, 5.74, 7.46), 0.82)
    line(*pts[0], *pts[2], SEPIA, 7, s(t, 7.47, 8.5), 0.89)
    ct.restore()
    dust(d, 0.8)
    legend(1)


def deck(t, d, p):
    full('cotejo', p, 1.08, 1.012, 0.487, 0.51, 0.5, 0.5)
    legend(1)


def sky(t, d, p):
    full('azul1', p, 1.18, 1.04, 0.435, 0.44, 0.5, 0.5)
    for u, v, w, g, j in seed[:115]:
        x = u * 1820 + 70
        y = v * 485 + 112
        dot(x, y, 1 + 2 * w, WHT, 0.4 + 0.24 * sin(t * (2 + j) + g * 10))
    for i, xx in enumerate([665, 495]):
        y = 377 + i * 162
        x = 167
        u = s(t, 12.25 + i * 0.84, 13.13 + i * 0.84) * (1 - s(t, 15.6, 16.6))
        if u:
            line(x, y, x + xx, y, WHT, 4, a=u)
            dot(x, y, 6, WHT, u)
            dot(x + xx, y, 6, WHT, u)
            for j in range(1, [2, 3][i]):
                line(x + xx * j / [2, 3][i], y - 10, x + xx * j / [2, 3][i], y + 10, WHT, 3, a=u)
            tx(['2 : 1', '3 : 2'][i], x + xx + 45, y + 15, 52, WHT, a=u)
    legend(1, True)


def drawing(t, d, p):
    full('azul0', p, 1.08, 1.02, 0.5, 0.5)
    grad(0, 0, 1580, 0, [(0, IVORY, 0.6), (0.6, IVORY, 0.37), (1, IVORY, 0)])
    xx = 283
    yy = 257
    b = 510
    square(xx, yy, b, s(d, 0.22, 1.92), s(d, 2.4, 3.72), I, A, 7)
    write('lado', t, 22.98, xx + b / 2, yy + b + 80, 49, I, 'i', align='c')
    ct.save()
    ct.translate(xx + 209, yy + 211)
    ct.rotate(-pi / 4)
    write('diagonal', t, 24.08, 0, 0, 45, A, 'i', align='c')
    ct.restore()
    legend(1)


def scene0(t, d, p):
    full('pregunta', p, 1.023, 1.13, 0.5, 0.5, 0.46, 0.44)
    legend(1)


def scene1(t, d, p):
    full('nav3', p, 1.025, 1.125, 0.5, 0.5, 0.479, 0.53)
    legend(1)


def air(t, d, p):
    full('sal', p, 1.22, 1.03, 0.58, 0.54, 0.5, 0.5)
    glint(d, 896)
    legend(1)


def water(t, d, p):
    full('espuma1', p, 1.042, 1.145, 0.5, 0.5, 0.488, 0.551)
    glint(d, 938)
    legend(1 - s(p, 0.32, 1))


def hit(t, d, p):
    full('espuma2', p, 1.094, 1.039, 0.49, 0.53, 0.5, 0.5)
    splash(d)
    glint(t, 871, 1080)
    bg(IVORY, 0.35 * (1 - s(d, 0, 0.22)))


def empty(t, d, p):
    full('espuma3', p, 1.039, 1.059, 0.5, 0.5, 0.505, 0.506)
    glint(t, 875)
    bg('#0F1117', s(t, 42.71, 43.5))


def book(t, d, p):
    full('azul0', p, 1.09, 1.025)
    glint(t, 969)
    grad(0, 0, 1440, 0, [(0, IVORY, 0.62), (0.55, IVORY, 0.46), (1, IVORY, 0.01)])
    for j, (s0, tex) in enumerate([(44.38, 'El mar.'), (46.91, 'La muerte de Hipaso.'), (50.71, 'El hombre expulsado.')]):
        write(tex, t, s0, 140, 346 + j * 136, 81, I if j != 2 else SEPIA, 'i' if j == 2 else '')
    bg(D, 1 - s(t, 43.5, 44.5))


def cards(t, d, p):
    sea()
    for j, item in enumerate([('El mar', '§ 88'), ('Hipaso', '§ 88'), ('El expulsado', '§ 246')]):
        x = 225 + j * 548 + (0.5 - j) * 430 * (1 - s(d, 0, 2.2))
        y = 336 + sin((d + j) * 0.57) * 10
        ct.save()
        ct.translate(x + 195, y + 134)
        ct.rotate((j - 1) * 0.06 * (1 - s(d, 1, 4)))
        tab(-210, -140, 420, 280)
        rect(-210, -140, 420, 280, P)
        mid(item[0], 5, 56, I, 1, 'i', 0, 386)
        label(item[1], 0, 84, 1, A, 30, 'c')
        ct.restore()
    mid('¿Una sola historia?', 818, 65, C, s(d, 3, 3.79), 'i')


def school(t, d, p):
    full('aprende1', p, 1.025, 1.105, 0.5, 0.5, 0.51, 0.49)
    dust(d)
    low(s(t, 64.1, 64.95) * (1 - s(t, 70.54, 71.94)), 'Imaginemos una clase.')
    bg(P, s(t, 71.91, 72.5))


def returnto(t, d, p):
    full('espuma3', p, 1.12, 1.01)
    glint(t, 875)
    grad(0, 0, 1270, 0, [(0, IVORY, 0.73), (0.8, IVORY, 0.4), (1, IVORY, 0)])
    write('¿Y con Hipaso?', d, 0.65, 126, 508, 91, I, 'i', 1 - s(t, 109, 110))
    a = s(t, 109.22, 110.18)
    bg(P, a * 0.83)
    square(755, 308, 419, s(t, 109.74, 111.64), s(t, 111.45, 112.89))
    bg(P, s(p, 0.95, 1))

scripts = {}
scripts['01a'] = (0, 43.5, [
    (0, startship, 0),
    (4.96, tablet, 0.84),
    (8.71, deck, 0.9),
    (11.92, sky, 0.98),
    (16.32, drawing, 0.99),
    (25.91, scene0, 1.09),
    (32.43, scene1, 0.25),
    (36.69, air, 0),
    (37.59, water, 0),
    (38.04, hit, 0),
    (39.56, empty, 0.84),
])
scripts['titulo'] = (0, 5, [
    (0, cover, 0),
])
scripts['01b'] = (43.5, 72.5, [
    (43.5, book, 0),
    (56.03, cards, 0.64),
    (62.97, school, 0.72),
])
scripts['01c'] = (103.5, end(1), [
    (103.5, returnto, 0.3),
])


def page246(t, d, p):
    sea()
    label('Jámblico    /    Sobre la vida pitagórica', 120, 121, 1, X, 30)
    tx('§ 246', 1796, 122, 40, C, 'r')
    y = 283 - 68 * s(d, 0.08, 4.2)
    place('img01', 143, y, 1634)
    a = s(t, 131.85, 132.63)
    pen(1340, y + 133, 336, a, A, 0.9)
    pen(247, y + 210, 528, s(t, 132.56, 133.18), A, 0.9)
    mid('Fíjense en los oyentes.', 865, 62, C, a, 'i')
    foot('Edición de L. Deubner, 1937  ·  p. 132  ·  SLUB Dresden', True)


def lectura(t, d, p):
    sea()
    label('Jámblico   /   § 246', 120, 120, 1, X, 31)
    tx('Traducción de A. Peña', 1799, 118, 30, PALE, 'r', 'i')
    line(120, 164, 1797, 164, PALE, 1.6, a=0.47)
    a = s(t, 134.45, 135)
    tx('«', 94, 435, 174, C, a=a)
    lines = [(134.71, 'Así, dicen que al primero que dio a conocer'), (137.25, 'la naturaleza de la conmensurabilidad y la'), (139.75, 'inconmensurabilidad a quienes no eran dignos'), (142.63, 'de participar de las enseñanzas'), (145.34, 'llegaron a aborrecerlo tanto que no solo lo expulsaron'), (148.18, 'de la comunidad y de la vida en común,'), (151.25, 'sino que también le erigieron una tumba, como si'), (154.44, 'aquel que había sido su compañero hubiese'), (156.76, 'abandonado la vida entre los hombres. »')]
    k = 0 if t < 145.22 else 1 if t < 151.12 else 2
    y = 370 - 302 * s(t, 144.94, 145.78) - 230 * s(t, 150.9, 151.73)
    for i, (z, st) in enumerate(lines):
        yy = y + i * 98
        if not 176 < yy < 1005:
            continue
        dark = 1 - 0.69 * s(t, 144.93, 145.75) if i < 4 else 1 - 0.69 * s(t, 150.95, 151.72) if i < 6 else 1
        dark *= s(yy, 205, 313)
        write(st, t, z - 0.35, 212, yy, 59, WHT, a=dark, d=0.52, maxw=1565)
    if 143.48 < t < 145.5:
        pen(215, y + 309, 862, s(t, 143.48, 144.68), C, 1 - s(t, 144.94, 145.49))
    if 153 < t:
        pen(864, y + 602, 396, s(t, 153.52, 154.12), C)


def dice(t, d, p):
    paper()
    head(2, 'Lo que cuenta Jámblico', 'El testimonio')
    mid('«Así, dicen…»', 545, 115, I, s(d, 0.1, 0.68), 'i')
    pen(898, 590, 336, s(d, 1.14, 1.91))
    mid('Un relato transmitido', 784, 62, T, s(t, 162.54, 163.54))


def verb2(t, d, p):
    paper()
    head(2, '«Al primero que dio a conocer…»', 'El testimonio')
    tab(192, 318, 1536, 478)
    place('img01', 192, 318, 1536)
    rect(1289, 330, 250 * s(d, 0.54, 1.63), 57, '#FFC545', 0.38)
    pen(1294, 391, 229, s(d, 1, 2.07), A)
    a = s(t, 169.65, 170.23) * (1 - s(t, 175.45, 176.14))
    mid('¿El primero que descubrió?', 913, 69, A, a, 'i')
    a = s(t, 176, 176.75)
    tx('ἐκφάναντα', 832, 912, 68, I, 'r', '', a, 'Noto Serif')
    line(888, 890, 1014, 890, G, 3, a=a)
    tx('dar a conocer', 1071, 911, 68, A, style='i', a=a)


def oyentes(t, d, p):
    paper()
    head(2, '¿A quiénes?', 'Los oyentes')
    write('«A quienes no eran dignos', t, 185.18, 960, 471, 91, I, 'i', align='c')
    write('de participar de las enseñanzas».', t, 186.62, 960, 599, 91, I, 'i', align='c')
    pen(447, 508, 343, s(t, 188.23, 188.98))
    mid('«Fue el primero que nos lo explicó».', 828, 58, T, s(t, 190.12, 191.1))


def erase(t, d, p):
    paper()
    head(2, 'La falta del divulgador', 'El texto y sus oyentes')
    a = 1 - s(t, 199.12, 199.85)
    mid('Al primero que dio a conocer…', 438, 72, I, 1)
    mid('a quienes no eran dignos de participar de las enseñanzas', 602, 56, A, a, 'i')
    line(253, 625, 1667, 625, G, 3, 1 - a, 0.7, (12, 18))
    mid('…llegaron a aborrecerlo.', 777, 72, I, s(t, 196, 196.83))
    mid('¿Por enseñar?', 942, 61, T, s(t, 204.15, 205.14), 'i')

scripts['02'] = (start(2), end(2), [
    (start(2), plate('relato0', 1.07, 1.21, 0.49, 0.5, 0.43, 0.49, ttl='Jámblico', by='Sobre la vida pitagórica', luz=0.8), 0),
    (123.04, page246, 0.79),
    (134.19, lectura, 0.53),
    (159.23, dice, 0.55),
    (165.7, verb2, 0.57),
    (182.54, oyentes, 0.63),
    (194.77, erase, 0.55),
])


def wall(t, d, p):
    full('patio0', p, 1.04, 1.27, 0.5, 0.5, 0.47, 0.56)
    ct.save()
    ct.translate(275 * s(d, 0.7, 8.8), 0)
    ct.move_to(-1000, 180)
    ct.line_to(830, 0)
    ct.line_to(120, 1080)
    ct.line_to(-1000, 1080)
    pat = cr.LinearGradient(200, 420, 640, 750)
    for i, o in [(0, 0.08), (0.67, 0.19), (0.96, 0.09), (1, 0)]:
        pat.add_color_stop_rgba(i, 0.21, 0.23, 0.13, o)
    ct.set_source(pat)
    ct.fill()
    ct.restore()
    dust(d)
    low(s(d, 0.8, 2) * (1 - s(d, 7.5, 9.7)), 'El umbral', 'Jámblico   ·   Sobre la vida pitagórica, §§ 72–76')


def dentro(t, d, p):
    full('patio1', p, 1.145, 1.017, 0.513, 0.51, 0.5, 0.5)
    dust(d, 0.65)
    low(s(d, 0.3, 1) * (1 - s(d, 6.76, 8.1)), '«Los de dentro»')


def lisis(t, d, p):
    full('relato1', p, 1.03, 1.16, 0.5, 0.5, 0.52, 0.54)
    dust(d)
    low(s(d, 0.55, 1.14), 'Una carta atribuida a Lisis', 'Los misterios de Eleusis')


def inside(t, d, p):
    full('aprende1', p, 1.15, 1.025, 0.53, 0.52, 0.5, 0.5)
    dust(d)
    low(s(t, 247.86, 248.4), '¿Y si es uno de los de fuera?')


def door(t, d, p):
    paper()
    head(3, '¿Quién puede escucharla?', 'La comunidad')
    mid('La misma demostración', 390, 51, I, 1, 'i')
    k = s(d, 0.23, 2.62)
    h = 155
    square(462, 541, h, k, s(d, 1.87, 2.74), I, A, 5)
    a = s(t, 254.12, 255.77)
    if a:
        ct.save()
        ct.translate(840 * a, 0)
        square(462, 541, h, 1, 1, T, A, 5)
        ct.restore()
    line(960, 486, 960, 796, G, 2, s(d, 0.12, 0.94), 0.6, (6, 12))
    mid('Los de fuera', 805, 53, G, 1, '', 540)
    mid('Los de dentro', 805, 53, T, a, '', 1380)
    mid('¿Qué quedaría de la acusación?', 961, 52, A, s(t, 258.32, 258.93), 'i')


def acuerdo(t, d, p):
    full('patio1', p, 1.09, 1.21, 0.51, 0.52, 0.52, 0.52)
    dust(d)
    low(s(d, 0.2, 0.88) * (1 - s(d, 4.52, 4.99)), 'De acuerdo en la geometría')
    low(s(d, 5, 5.58), 'En desacuerdo sobre divulgarla')


def plutarco(t, d, p):
    full('aprende0', p, 1.03, 1.24, 0.5, 0.5, 0.52, 0.47)
    low(s(d, 0.35, 1.07), 'Un escrito de geometría', 'Plutarco  ·  Vida de Numa, 22.3')


def dudap(t, d, p):
    paper()
    head(3, 'Plutarco', 'Vida de Numa, 22.3')
    a = s(t, 275.98, 276.88)
    mid('¿De qué trataba el escrito?', 484, 82, I, a, 'i')
    mid('Plutarco no lo precisa.', 621, 60, G, s(t, 278.63, 279.31))
    line(540, 708, 1380, 708, G, 2, s(t, 280.32, 281.38), 0.53)
    mid('Llegó a quien no debía recibirlo.', 853, 66, T, s(t, 282, 283.2))


def stone(t, d, p):
    full('patio2', p, 1.04, 1.23, 0.5, 0.5, 0.468, 0.526)
    dust(d, 0.53)
    low(s(t, 295.19, 295.88), '¿Una tumba para un hombre vivo?')


def como(t, d, p):
    sea()
    label('Jámblico   /   § 246', 120, 120, 1, X, 31)
    place('img01', 190, 211, 1540)
    pen(1160, 606, 170, s(t, 302.18, 302.99), A)
    mid('«como si»', 844, 111, C, s(t, 301.89, 302.37), 'i')


def seat(t, d, p):
    full('patio3', p, 1.018, 1.19, 0.5, 0.5, 0.555, 0.53)
    dust(d, 0.82)
    grad(0, 0, 1160, 0, [(0, IVORY, 0.74), (0.62, IVORY, 0.53), (1, IVORY, 0)])
    for j, q in enumerate(['«como si aquel que había', 'sido su compañero hubiese', 'abandonado la vida', 'entre los hombres».']):
        write(q, d, 0.28 + j * 0.97, 112, 382 + j * 99, 59, SEPIA if j == 0 else I, 'i', maxw=879)


def vacant(t, d, p):
    full('patio2', p, 1.32, 1.014, 0.446, 0.56, 0.5, 0.5)
    dust(d)
    bg(D, s(t, 321.98, 322.85))

scripts['03'] = (start(3), end(3), [
    (start(3), wall, 0),
    (221.14, plate('azul3', 1.17, 1.025, 0.48, 0.51, bird=(640, 293, 3, 0.5)), 1.12),
    (226.34, dentro, 0.91),
    (234.59, lisis, 1),
    (243.84, inside, 1.08),
    (251.98, door, 0.48),
    (260.62, acuerdo, 0.7),
    (269.33, plutarco, 0.9),
    (275.86, dudap, 0.47),
    (285.89, plate('patio0', 1.21, 1.079, 0.452, 0.51, 0.47, 0.52, luz=0.7), 1.06),
    (291.42, stone, 1.55),
    (299.52, como, 0.52),
    (303.48, seat, 0.97),
    (309.51, plate('patio3', 1.12, 1.034, 0.53, 0.5, 0.5, 0.5, luz=0.85), 0.63),
    (314.57, vacant, 1.66),
])


def alej(t, d, p):
    full('relato2', p, 1.032, 1.16, 0.5, 0.5, 0.555, 0.5)
    glint(d, 873, 1090)
    birds(d, 100, 177, 6, 0.74)
    low(s(t, 542.16, 543), 'Papo de Alejandría', 'Comentario al libro X de los Elementos de Euclides')


def arabe(t, d, p):
    sea()
    label('Papo     /     Libro X, I, § 2', 122, 125, 1, X, 31)
    tx('Texto árabe', 1796, 125, 39, C, 'r', 'i')
    sc = s(t, 557.5, 561.71)
    w = 1280 + 346 * sc
    x = (W - w) / 2
    y = 231 - 37 * sc
    place('img06', x, y, w)
    a = s(t, 562.81, 563.62)
    pen(x + 0.505 * w, y + 0.253 * w, w * 0.093, a, A)
    mid('«Se ahogó».', 925, 78, C, a, 'i')
    foot('W. Thomson, 1930, p. 192', True)


def suter(t, d, p):
    bg(P)
    head(6, 'El verbo de la traducción', 'La muerte en el mar')
    mid('Heinrich Suter', 411, 50, G, 1, '', 528)
    mid('Texto árabe', 411, 50, G, s(t, 576.98, 577.76), '', 1390)
    line(960, 349, 960, 852, G, 2, s(t, 571.2, 573.3), 0.51)
    mid('erfand', 572, 112, A, s(t, 567.14, 568.14), 'i', 528)
    pen(368, 613, 313, s(t, 569.34, 570.66))
    mid('«descubrió»', 748, 68, I, s(t, 570.6, 571.4), '', 528)
    mid('dar a conocer', 590, 73, T, s(t, 578.45, 579.23), 'i', 1390)
    mid('y difundir', 703, 73, T, s(t, 580.41, 581.35), 'i', 1390)
    foot('H. Suter, 1922, p. 14                                                          W. Thomson, 1930, p. 192')


def switch(t, d, p):
    sea()
    label('Otra vez, la frase del alumno', 960, 240, 1, X, 32, 'c')
    mid('Fue el primero que…', 476, 83, WHT)
    a = s(t, 585.11, 586.18)
    mid('lo explicó', 681, 91, PALE, 1, 'i', 960 - a * 421)
    line(836, 657, 1084, 657, C, 3, a)
    if a > 0.91:
        line(1084, 657, 1063, 642, C, 3)
        line(1084, 657, 1063, 672, C, 3)
    mid('lo descubrió', 681, 91, C, s(t, 586, 587), 'i', 1401)
    pen(1154, 738, 497, s(t, 589.32, 590.58), C)


def deriva(t, d, p):
    full('azul2', p, 1.27, 1.012, 0.56, 0.49, 0.5, 0.5)
    glint(d, 195, 1110, 35, 1880, 0.46)
    grad(0, 0, 1288, 0, [(0, '#232B24', 0.81), (0.59, '#232B24', 0.54), (1, D, 0)])
    label('Papo   /   La parábola', 122, 166, 1, WHT, 32)
    write('A la deriva', t, 597.2, 126, 482, 87, WHT, 'i')
    write('en un mar de', t, 599.4, 126, 600, 87, WHT, 'i')
    write('desemejanza', t, 601.41, 126, 718, 87, WHT, 'i')


def manus(k, x, y, w, h, cx, cy, scale, alpha=1):
    ct.save()
    ct.rectangle(x, y, w, h)
    ct.clip()
    ct.translate(x + w / 2, y + h / 2)
    ct.scale(scale, scale)
    ct.translate(-cx, -cy)
    ct.set_source_surface(pic(k))
    ct.get_source().set_extend(cr.EXTEND_PAD)
    ct.paint_with_alpha(alpha)
    ct.restore()


def esc(t, d, p):
    sea()
    label('Euclides    /    Escolio X.1', 119, 111, 1, X, 28)
    tx('Vaticano griego 190', 119, 253, 62, WHT)
    tx('Parte I, f. 136r', 119, 334, 49, C, style='i')
    a = s(t, 608.95, 614.64)
    sc = interp(0.482, 1.24, a)
    x, y = (interp(700, 443, a), interp(910, 1261, a))
    w, h = (853, 926)
    manus('img07', 953, 76, w, h, x, y, sc)

    def ref(xp, yp):
        return (953 + w / 2 + (xp - x) * sc, 76 + h / 2 + (yp - y) * sc)
    xx, yy = ref(440, 1192)
    zz = s(t, 611.9, 613.31)
    pen(xx, yy, 107 * sc, zz, A)
    tx('La nota al margen', 119, 590, 52, PALE, a=s(t, 610.8, 611.7))
    a = s(t, 615, 616.21)
    tx('Un escolio', 119, 691, 75, WHT, style='i', a=a)
    tx('«Sufrió un naufragio».', 119, 860, 65, C, style='i', a=s(t, 619.04, 620.77), maxw=787)
    foot('Biblioteca Apostólica Vaticana', True)


def abuelo(t, d, p):
    full('relato3', p, 1.035, 1.193, 0.5, 0.5, 0.549, 0.52)
    glint(d, 681, 753, 653, 1024, 0.41)
    low(s(t, 627.16, 628.08), '«Me lo contó él mismo».')


def naufragio(t, d, p):
    paper()
    head(6, 'Dos relatos del mar', 'Papo y el escolio')
    for i, (label1, st) in enumerate([('Papo', '«Se ahogó».‘'), ('Escolio X.1', '«Sufrió un naufragio».')]):
        a = s(d, 0.34 + i * 1.04, 1.04 + i * 1.04)
        x = 491 + 899 * i
        label(label1, x, 474, a, T, 34, 'c')
        mid(st.rstrip('‘'), 605, 68, I, a, 'i', x, 800)
    line(908, 370, 908, 737, G, 2, s(d, 0.35, 1.77), 0.48)
    mid('¿Pudo sobrevivir?', 862, 66, A, s(t, 635.48, 636.38), 'i')


def exegesis(t, d, p):
    paper()
    head(6, '¿Dónde aparece el cuadrado?', 'El escolio')
    square(320, 419, 370, s(d, 0.4, 1.8), s(d, 1.76, 3.54), w=6)
    write('En la explicación', t, 644.14, 933, 502, 76)
    write('matemática.', t, 644.87, 933, 610, 76, T, 'i')
    write('¿Y en el descubrimiento?', t, 649.18, 933, 798, 55, A, 'i', maxw=810)


def otro(t, d, p):
    sea()
    label('Vaticano griego 204   /   f. 204r', 120, 111, 1, X, 31)
    tx('Biblioteca Apostólica Vaticana', 1798, 111, 29, PALE, 'r', '', 1, 'Inter')
    a = s(d, 0.14, 2.62)
    u = interp(618, 517, a)
    v = interp(578, 415, a)
    sc = interp(1.425, 2.115, a)
    manus('img08', 117, 180, 1686, 618, u, v, sc)

    def xy(x, y):
        return (960 + (x - u) * sc, 489 + (y - v) * sc)
    a = s(t, 655.15, 656.58)
    line(*xy(158, 503), *xy(839, 483), A, 5, a, 0.89)
    mid('La décima línea', 929, 61, C, s(d, 0.74, 1.72), 'i')


def dos(t, d, p):
    sea()
    label('Los testigos del relato', 121, 111, 1, X, 33)
    for i, (key, titulo, cx, cy, sc) in enumerate([('img07', 'Vat. gr. 190, I, f. 136r', 438, 1291, 1.35), ('img08', 'Vat. gr. 204, f. 204r', 495, 437, 1.13)]):
        x = 121 + i * 882
        manus(key, x, 190, 796, 424, cx, cy, sc)
        mid(titulo, 691, 43, WHT, 1, 'i', x + 398)
        line(x + 398, 747, 960, 811, C, 3, s(d, 2.55, 4.98))
    mid('Dos copias de la misma anotación', 906, 67, C, s(t, 663.28, 664.32))
    mid('Entre sus fuentes, el comentario de Papo  ·  B. Vitrac', 999, 37, PALE, s(t, 667.02, 667.96), '', 960, 1680, 'Inter')

scripts['06'] = (start(6), end(6), [
    (start(6), alej, 0),
    (555.99, arabe, 0.93),
    (565.78, suter, 0.54),
    (582.73, switch, 0.66),
    (591.52, deriva, 1.11),
    (606.06, esc, 1.18),
    (622.04, abuelo, 0.84),
    (632.04, naufragio, 0.59),
    (637.81, exegesis, 0.39),
    (652.46, otro, 0.59),
    (658.36, dos, 0.44),
])


def mundos(t, d, p):
    full('azul1', p, 1.035, 1.23, 0.5, 0.5, 0.635, 0.445)
    for u, v, w, g, j in seed[:100]:
        dot(70 + u * 1410, 42 + v * 458, 1.2 + 2 * w, WHT, 0.43 + 0.31 * sin(t * (2 + j) + g * 10))
    glint(d, 914, 1130, 110, 1690, 0.65)
    low(s(d, 0.2, 0.95) * (1 - s(p, 0.83, 0.99)), '¿Qué habría quedado en ruinas?')


def principios(t, d, p):
    sea()
    label('Aristóteles     /     Metafísica   A.5', 122, 121, 1, X, 33)
    line(122, 168, 1798, 168, PALE, 2, s(d, 0.29, 1.33), 0.4)
    mid('Los principios de las matemáticas', 397, 78, WHT, s(t, 679.15, 680.15))
    line(960, 462, 960, 578, C, 3, s(t, 681.62, 682.72))
    dot(960, 583, 7, C, s(t, 682.68, 683))
    mid('principios de las cosas', 722, 88, C, s(t, 682.55, 683.39), 'i')
    foot('Metafísica, 985b23–986a3  ·  Paráfrasis', True)


def anylen(t, d, p):
    paper()
    label('¿Se sigue de ahí?', 143, 171, 1, T, 34)
    for j, n in enumerate((7, 4)):
        x = 249
        y = 328 + 186 * j
        line(x, y, x + n * 185, y, I, 9, s(d, 0.35 + 1.04 * j, 1.39 + 1.04 * j))
        for i in range(n):
            a = s(t, 689.08 + 0.38 * i + 0.32 * j, 689.62 + 0.38 * i + 0.32 * j)
            line(x + i * 185, y, x + i * 185 + 185, y, A, 10, a)
            line(x + i * 185, y - 23, x + i * 185, y + 23, A, 5, a)
            if i == n - 1:
                line(x + (i + 1) * 185, y - 23, x + (i + 1) * 185, y + 23, A, 5, a)
    line(249, 738, 434, 738, A, 10, s(t, 688.22, 688.96))
    write('¿Una medida común para cualquier par?', t, 689.54, 516, 758, 60, A, 'i', maxw=1259)


def crisis(t, d, p):
    paper()
    head(7, 'La hipótesis de una crisis', 'Historia de una hipótesis')
    tx('Wilbur R. Knorr', 121, 986, 33, G, a=s(t, 697.12, 697.96), face='Inter')
    tx('2001    /    pp. 126–127', 422, 986, 33, G, a=s(t, 697.38, 698.23), face='Inter')
    line(133, 568, 1797, 568, T, 3, s(t, 695.15, 697.36), 0.46)
    for i, (when, who, at, yr) in enumerate([('1887', 'Paul Tannery', 699.06, 700.3), ('1928', 'Hasse y Scholz', 702.76, 703.94)]):
        x = 516 + i * 882
        a = s(t, at, at + 0.62)
        dot(x, 568, 12, T, a)
        write(who, t, at, x, 461, 75, I, align='c')
        write(when, t, yr, x, 708, 87, A, 'i', align='c')
    mid('La analogía con las crisis modernas de fundamentos', 854, 51, T, s(t, 705.53, 706.4))


def pregunta7(t, d, p):
    full('relato0', p, 1.22, 1.035, 0.452, 0.48, 0.5, 0.5)
    dust(d, 0.69)
    low(s(d, 0.35, 1), '¿De qué época es la pregunta?')


def plat(t, d, p):
    full('patio1', p, 1.026, 1.145, 0.5, 0.5, 0.47, 0.52)
    dust(t, 0.7)
    low(s(t, 721.26, 722.29), 'La clase de Teodoro', 'Platón  ·  Teeteto, 147d–148b')


def tres(t, d, p):
    paper()
    label('Platón   /   Teeteto', 124, 128, 1, T, 33)
    a = s(d, 0.16, 2.41)
    x = 195
    y = 267
    b = 555
    rect(x, y, b, b, PALE, 0.48 * s(d, 1.37, 2.65))
    square(x, y, b, a, 0, I, A, 6)
    line(x, y + b, x + b, y + b, A, 10, s(d, 1.74, 2.72))
    mid('3 pies²', 583, 82, I, s(t, 728.73, 729.64), 'i', x + b / 2)
    write('lado', t, 727.75, x + b / 2, 903, 50, A, 'i', align='c')
    x = 1030
    u = b / sqrt(3)
    line(x, 395, x + u, 395, T, 8, s(t, 730.71, 731.66))
    for zz in [x, x + u]:
        line(zz, 372, zz, 418, T, 5, s(t, 731.29, 731.79))
    write('1 pie', t, 731.08, x + u + 51, 417, 61, T, 'i')
    write('El lado y el pie son', t, 731.68, x, 614, 64, I)
    write('inconmensurables.', t, 732.61, x, 706, 72, A, 'i')


def absu(t, d, p):
    sea()
    label('Aristóteles   /   Analíticos primeros', 131, 136, 1, X, 32)
    line(128, 194, 1795, 194, PALE, 2, s(d, 0.25, 1.15), 0.47)
    square(221, 333, 471, s(d, 1.22, 3.33), s(d, 4.1, 6.01), WHT, C, 7)
    write('Reducción', t, 736.65, 914, 435, 84, WHT)
    write('al absurdo', t, 737.48, 914, 539, 84, WHT, 'i')
    write('Lo impar y lo par', t, 740.62, 914, 737, 69, C, 'i')
    foot('Analíticos primeros I.23, 41a23–27', True)


def sinnombre(t, d, p):
    paper()
    mid('Platón   ·   Aristóteles', 416, 79, I)
    mid('En estos pasajes, ninguno nombra a Hipaso.', 626, 66, A, s(d, 0.5, 1.21), 'i')
    font('Lora', 66, 'i')
    dx = ct.text_extents('Hipaso').x_advance
    right = 960 + ct.text_extents('En estos pasajes, ninguno nombra a Hipaso.').x_advance / 2 - 17
    pen(right - dx, 666, dx, s(d, 1.68, 2.64))


@lru_cache(None)
def qr():
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=4)
    q.add_data('https://matematicaabierta.cl/blog/que-dice-realmente-jamblico-sobre-hipaso.html')
    q.make(fit=True)
    return q.get_matrix()


def art(t, d, p):
    sea()
    label('Matemática Abierta     /     Artículo', 126, 178, 1, X, 32)
    tx('¿Qué dice realmente', 121, 384, 88, WHT)
    tx('Jámblico sobre Hipaso?', 121, 495, 90, C, style='i', maxw=1054)
    line(126, 579, 1071, 579, X, 2, s(d, 0.67, 1.69), 0.55)
    write('Traducciones y variantes', d, 0.69, 123, 683, 49, WHT)
    write('Facsímiles de los manuscritos', d, 3.05, 123, 762, 49, WHT)
    write('Enlace en la descripción', d, 3.82, 123, 915, 36, X, face='Inter')
    v = qr()
    u = 11
    n = len(v) * u
    x = 1513 - n // 2
    y = 519 - n // 2
    rect(x, y, n, n, '#FFFFFF')
    ink(D)
    for j, fl in enumerate(v):
        for k, pt in enumerate(fl):
            if pt:
                ct.rectangle(x + k * u, y + j * u, u, u)
    ct.fill()
    mid('matematicaabierta.cl', y + n + 77, 39, PALE, 1, '', 1513, 586, 'Inter')


def borrar(t, d, p):
    full('nav0', p, 1.131, 1.017, 0.51, 0.5, 0.5, 0.5)
    glint(d, 855, 1110, 0, 1870)
    ct.push_group()
    paper()
    paint = ct.pop_group()
    bloom(None, paint, s(t, 761.69, 764.39), 2)
    a = 1 - s(t, 763.41, 764.89)
    tx('Hipaso', 205, 492, 124, I, style='i', a=a)
    b = 507
    square(960 - b / 2, 544 - b / 2, b, s(t, 763.25, 765.86), s(t, 765.98, 767.53), I, A, 7)

scripts['07'] = (start(7), end(7), [
    (start(7), mundos, 0),
    (677.41, principios, 0.53),
    (684.91, anylen, 0.38),
    (693.44, crisis, 0.52),
    (709.34, pregunta7, 0.96),
    (715.18, plat, 1.02),
    (725.16, tres, 0.55),
    (734.76, absu, 0.5),
    (744.49, sinnombre, 0.53),
    (748.82, art, 0.55),
    (759.56, borrar, 0.87),
])


def cinco(cx, cy, r, d, main=I, acc=A, aux=T):
    v = [(cx + r * cos(-pi / 2 + k * tau / 5), cy + r * sin(-pi / 2 + k * tau / 5)) for k in range(5)]
    path(v + [v[0]], main, 6, s(d, 0, 1.21))
    for j, k in enumerate((0, 2, 4, 1, 3)):
        line(*v[k], *v[(k + 2) % 5], aux, 3, s(d, 0.9 + 0.32 * j, 1.56 + 0.32 * j), 0.52)
    line(*v[-1], *v[1], acc, 7, s(d, 2.23, 3.41))
    line(*v[-1], *v[0], aux, 7, s(d, 1.8, 2.77))


def fritz(t, d, p):
    paper()
    label('12    /    El lugar de la tumba', 127, 125, 1, T, 31)
    line(125, 185, 1793, 185, G, 1.7, a=0.5)
    cinco(486, 599, 307, d + 3.44)
    write('Kurt von Fritz', t, 1391.12, 923, 407, 75, I)
    write('1945', t, 1391.49, 923, 511, 66, A, 'i')
    line(926, 569, 1730, 569, G, 1.8, s(t, 1392.68, 1394.3), 0.6)
    write('Una hipótesis sobre', t, 1393.58, 923, 698, 61, T)
    write('el descubrimiento', t, 1394.61, 923, 786, 61, T, 'i')


def decara(t, d, p):
    sea()
    label('Del dodecaedro al pentágono', 126, 131, 1, X, 30)
    cinco(495, 570, 311, d + 0.75, WHT, C, X)
    a = s(t, 1402.3, 1403.4)
    tx('El lado y la diagonal', 941, 458, 68, WHT, a=a)
    tx('son inconmensurables.', 941, 563, 69, C, style='i', a=s(t, 1404, 1405.41))
    line(943, 656, 1733, 656, PALE, 2, s(t, 1406.95, 1407.66), 0.47)
    write('¿Lo demostró Hipaso?', t, 1407.69, 939, 772, 70, X, 'i')


def volta(t, d, p):
    full('sal', p, 1.047, 1.26, 0.506, 0.5, 0.6, 0.508)
    glint(d, 899, 1130)
    a = s(d, 0.61, 1.56) * (1 - s(d, 3.51, 4.42))
    label('La leyenda', 125, 165, a, I, 30)


def adios(t, d, p):
    full('espuma0', p, 1.24, 1.02, 0.62, 0.48, 0.5, 0.5)
    glint(d, 939, 1110, 11, 890)
    for j, (st, at) in enumerate((('El cuadrado', 1417.82), ('La crisis', 1420.22))):
        a = s(t, at, at + 0.61) * (1 - s(t, 1421.71, 1422.98))
        tx(st, 142, 387 + 122 * j, 77, I, a=a)


def vacio(t, d, p):
    full('espuma3', p, 1.193, 1.011, 0.57, 0.51, 0.5, 0.5)
    glint(d, 864, 1120)
    grad(0, 0, 1190, 0, [(0, IVORY, 0.69), (0.6, IVORY, 0.32), (1, IVORY, 0)])
    write('¿Cómo murió Hipaso?', t, 1428.72, 135, 340, 85, I, 'i', maxw=955)
    write('No lo sabemos.', t, 1432.29, 135, 464, 86, SEPIA)


def nos(t, d, p):
    paper()
    label('12     /     El testimonio de un alumno', 125, 138, 1, T, 31)
    line(125, 195, 1793, 195, G, 2, a=0.48)
    a, b, c = ('«Fue el primero que ', 'nos', ' lo explicó».')
    font('Lora', 88, '')
    l, m, r = (ct.text_extents(k).x_advance for k in [a, b, c])
    x = (1920 - l - m - r) / 2
    y = 550
    tx(a, x, y, 88, I)
    tx(c, x + l + m, y, 88, I)
    f = s(t, 1455.7, 1456.91)
    line(x + l, y + 21, x + l + m, y + 21, G, 3, 1, 1 - f, (10, 10))
    tx(b, x + l, y - 77 * (1 - f), 88, A, a=f)
    pen(x + l, y + 25, m, s(t, 1456.45, 1457.22))


def pase(t, d, p):
    full('aprende0', p, 1.28, 1.013, 0.46, 0.46, 0.5, 0.5)
    dust(d, 0.7)


def pruebas(t, d, p):
    paper()
    mid('Elijan una demostración', 173, 77, I)
    line(112, 249, 1807, 249, G, 1.7, s(d, 0.13, 1.2), 0.58)
    for j, (x, k) in enumerate(zip([373, 960, 1547], ['Descenso', 'Paridad', 'Pentágono'])):
        a = s(d, 0.08 + 0.45 * j, 0.67 + 0.45 * j)
        y = 559
        mid(k, 852, 54, I, a, 'i', x)
        tt = d - 0.46 * j
        if j == 0:
            h = 239
            v = h * (sqrt(2) - 1)
            square(x - 186, y + 122 - h, h, s(tt, 0.11, 1.25), s(tt, 0.63, 1.56), I, T, 6)
            square(x + 93, y + 122 - v, v, s(tt, 1.33, 2.17), s(tt, 2.18, 2.61), I, A, 5)
        if j == 1:
            for m in [0, 1]:
                for l in range(6 + m):
                    dot(x - 147 + l * 49, 509 + m * 109, 15, A if l == 6 else T, s(tt, 0.07 + 0.13 * l, 0.54 + 0.13 * l))
                for o in range(3):
                    line(x - 164 + o * 98, 543 + m * 109, x - 83 + o * 98, 543 + m * 109, I, 3, s(tt, 1.11 + 0.22 * o, 1.52 + 0.22 * o), 0.74)
        if j == 2:
            cinco(x, 550, 173, tt)


def aula(t, d, p):
    full('aprende3', p, 1.245, 1.019, 0.591, 0.551, 0.5, 0.5)
    birds(d, 95, 118, 4, 0.69)
    glint(d, 543, 576, 116, 401, 0.23)


def firma(t, d, p):
    sea()
    dust(d, 0.37)
    a = s(t, 1516.74, 1518.83)
    place('logo', 304, 387, 1312, a=a)
    line(669, 676, 1251, 676, C, 2.5, s(t, 1517.92, 1519.22), 0.77)
    mid('matematicaabierta.cl', 777, 42, PALE, s(t, 1518.23, 1519.39), '', 960, 1000, 'Inter')


def creditos(t, d, p):
    sea()
    label('Matemática Abierta   /   Ensayo audiovisual', 960, 136, 1, X, 29, 'c')
    mid('¿Qué dice realmente Jámblico sobre Hipaso?', 261, 60, WHT, 1, 'i')
    mid('Locución con ElevenLabs   ·   Acuarelas generadas con IA   ·   Animación matemática en Manim', 364, 35, PALE, 1, '', 960, 1750, 'Inter')
    mid('Facsímiles de la Biblioteca Medicea Laurenziana y la Biblioteca Apostólica Vaticana', 427, 33, PALE, 1, '', 960, 1740, 'Inter')
    line(566, 520, 1354, 520, X, 1.7, 1, 0.48)
    label('Música de apertura', 960, 615, 1, X, 27, 'c')
    mid('«Simple Piano Logo», de _MC5_', 709, 56, C)
    mid('Freesound 524847   ·   CC BY 4.0   ·   Versión de 7 s, fundido de 0,65 s y ajuste de −18 dB', 788, 33, WHT, 1, '', 960, 1740, 'Inter')
    mid('freesound.org/people/_MC5_/sounds/524847/    ·    creativecommons.org/licenses/by/4.0/', 862, 31, PALE, 1, '', 960, 1766, 'Inter')
    bg('#040d13', s(t, 1530.17, 1531.1))

scripts['12'] = (start(12), end(12) + 10, [
    (start(12), fritz, 0),
    (1399.51, decara, 0.61),
    (1410.94, volta, 0.96),
    (1417.27, adios, 0.91),
    (1422.54, vacio, 1.09),
    (1434.53, plate('cotejo', 1.13, 1.018, 0.482, 0.505, 0.5, 0.5, luz=0.55), 1.02),
    (1443.43, plate('patio2', 1.054, 1.2, 0.5, 0.5, 0.52, 0.57, luz=0.57), 0.89),
    (1447.18, plate('umbral', 1.012, 1.136, 0.5, 0.5, 0.57, 0.5, luz=0.52), 0.97),
    (1452.37, nos, 0.48),
    (1458.18, plate('aprende1', 1.025, 1.19, 0.5, 0.5, 0.55, 0.5, luz=0.64), 0.88),
    (1465.52, pase, 1.02),
    (1469.14, plate('aprende2', 1.23, 1.024, 0.44, 0.56, 0.5, 0.5, luz=0.45), 0.91),
    (1476.47, plate('patio3', 1.17, 1.026, 0.54, 0.532, 0.5, 0.5, luz=0.81), 1.1),
    (1480.81, plate('aprende2', 1.35, 1.103, 0.62, 0.52, 0.53, 0.49, luz=0.56), 1.08),
    (1484.11, plate('aprende3', 1.325, 1.022, 0.393, 0.51, 0.5, 0.5, bird=(58, 139, 4, 0.635)), 1.06),
    (1494.34, pruebas, 0.84),
    (1502.69, pase, 1.11),
    (1506.56, aula, 0.94),
    (1514.58, firma, 1.41),
    (1521.13, creditos, 0.66),
])


# Ampliación filológica. Tiempos locales de A y B en segundos.


def blend(f, alpha):
    if alpha < 0.002:
        return
    if alpha > 0.998:
        f()
        return
    ct.push_group()
    f()
    ct.pop_group_to_source()
    ct.paint_with_alpha(alpha)


def pane(key, t, start, dur, za, zb, x=0.5, y=0.5, xe=0.5, ye=0.5, dissolve=0.72):
    if t < start:
        return
    p = clamp((t - start) / dur)

    def layer():
        full(key, p, za, zb, x, y, xe, ye)
        dust(t, 0.38)
    blend(layer, s(t, start, start + dissolve))


def band(t, i, e, sz=0.54):
    return s(t, i, i + sz) * (1 - s(t, e - sz, e))


def greek(txt, tl, x, y, size, a, cc=WHT, acc='#FFE3AF', align='left'):
    tx(txt, x, y + 12 * (1 - a), size, cc, align=align, a=a, face='Noto Serif', maxw=880)
    tx(tl, x, y + 83 + 14 * (1 - a), size * 0.61, acc, align=align, style='i', a=a, maxw=860)


def shade(a):
    grad(0, 205, 0, 1010, [(0, '#10211F', 0), (0.35, '#122520', 0.68 * a), (0.57, '#122520', 0.77 * a), (0.79, '#13201C', 0.86 * a), (1, '#17251F', 0.9 * a)])


def srcLabel(x, y, k, a):
    if a <= 0:
        return
    line(x, y - 11, x + 64, y - 11, '#E8B67B', 3.4, a, a)
    label(k, x + 84, y, a, '#FFECCA', 28, 'left', 2)


def ashot(t):
    full('5730', 0, 1, 1)
    if t < 15.98:
        pane('A0', t, 0.045, 16, 1.027, 1.115, 0.5, 0.5, 0.56, 0.47, 0.95)
    if t < 24.7:
        pane('A1', t, 14.97, 10, 1.026, 1.16, 0.5, 0.5, 0.475, 0.474, 0.98)
    if t < 28.51:
        pane('A2', t, 23.62, 5.3, 1.12, 1.002, 0.4, 0.43, 0.5, 0.5, 0.68)
    if t < 37.2:
        pane('A3', t, 27.36, 10, 1.095, 1.018, 0.56, 0.49, 0.5, 0.46, 0.88)
    pane('A0', t, 36.06, 8.55, 1.36, 1.17, 0.685, 0.554, 0.576, 0.53, 1.02)
    a = band(t, 0.95, 14.95, 0.65)
    if a > 0:
        shade(a * (0.85 + 0.15 * s(t, 7.95, 9.3)))
        srcLabel(120, 716 - 232 * s(t, 7.9, 9.3), 'Jámblico   /   Vida pitagórica   ·   § 72', a)
        g = s(t, 9.33, 9.92) * a
        greek('ἐσωτερικοί', 'esōterikoí', 120, 642, 110, g)
        q = band(t, 11.43, 14.95)
        line(920, 571, 920, 726, '#E6C594', 2, q, q * 0.73)
        tx('«Los de dentro»', 1014, 657, 71, WHT, style='i', a=q)
    b = band(t, 30.8, 36.21, 0.52)
    if b > 0:
        shade(b)
        greek('ἐσωτερικοί', 'esōterikoí', 120, 645, 104, b)
        q = s(t, 34.16, 34.76) * b
        line(915, 564, 915, 720, '#E6C594', 2, q, q * 0.73)
        tx('esotérico', 1014, 662, 88, WHT, style='i', a=q)
    if t > 43.32:
        place('5925', 0, 0, W, H, s(t, 43.32, 44.375))


def measureScene(t):
    bg(P)
    label('El lado y la diagonal', 133, 145, 1, T, 32)
    line(131, 190, 1786, 190, G, 2, a=0.3)
    x, y, d = (220, 255, 500)
    u = s(t, 42.2, 44.25)
    v = s(t, 44.95, 45.89)
    path([(x, y + d), (x + d, y + d), (x + d, y), (x, y), (x, y + d)], I, 6, u)
    line(x, y + d, x + d, y, A, 7, v)
    for xx, yy in [(x, y + d), (x + d, y)]:
        dot(xx, yy, 8, A, v)
    seg = s(t, 43.9, 44.49)
    line(x, y + d, x + d, y + d, T, 8, seg)
    tx('lado', x + d / 2, 818, 46, T, 'c', 'i', seg)
    ct.save()
    ct.translate(x + d * 0.5 - 24, y + d * 0.5 - 18)
    ct.rotate(-pi / 4)
    tx('diagonal', 0, -1, 42, A, 'c', 'i', v)
    ct.restore()
    r = s(t, 45.82, 46.43)
    tx('Sin medida común', 968, 464, 72, I, a=r, maxw=795)
    line(970, 533, 1748, 533, G, 2, r, 0.39 * r)
    write('¿Podrían demostrarlo?', t, 50.23, 968, 661, 67, A, 'i', maxw=813)


def bshot(t):
    full('8028', 0, 1, 1)
    if t < 11.9:
        pane('B0', t, 0, 11.9, 1.015, 1.13, 0.51, 0.5, 0.48, 0.49, 0.91)
    if t < 17.85:
        pane('B1', t, 10.97, 7.2, 1.116, 1.017, 0.55, 0.49, 0.5, 0.5, 0.85)
    if t < 26.6:
        pane('B2', t, 16.57, 10, 1.016, 1.145, 0.5, 0.5, 0.5, 0.54, 0.97)
    if t < 42.4:
        pane('B3', t, 25.29, 16.8, 1.044, 1.234, 0.52, 0.5, 0.496, 0.54, 1.0)
    a = band(t, 1.23, 11.37, 0.58)
    if a > 0:
        shade(a * (0.85 + 0.15 * s(t, 5.3, 6.8)))
        srcLabel(120, 715 - 241 * s(t, 5.5, 6.7), 'Jámblico   /   Vida pitagórica   ·   §§ 81–82', a)
        l = s(t, 6.73, 7.24) * a
        r = s(t, 8.71, 9.24) * a
        greek('ἀκουσματικοί', 'akousmatikoí', 120, 639, 101, l)
        line(942, 528, 942, 742, '#F3D2A1', 2, r, r * 0.69)
        greek('μαθηματικοί', 'mathēmatikoí', 1040, 639, 101, r)
    a = band(t, 12.65, 16.89, 0.43)
    if a > 0:
        shade(a)
        greek('ἀκούσματα', 'akoúsmata', 119, 628, 107, a)
        tx('«Los dichos que habían oído»', 894, 662, 61, WHT, style='i', a=a * s(t, 14.48, 15.04), maxw=924)
    a = band(t, 17.48, 25.62, 0.68)
    if a > 0:
        shade(a)
        greek('μαθηματικοί', 'mathēmatikoí', 120, 633, 105, a)
        srcLabel(122, 478, 'Jámblico   /   Vida pitagórica   ·   § 88', a)
        q = s(t, 22.55, 23.2) * a
        tx('La demostración', 1045, 657, 69, WHT, style='i', a=q, maxw=760)
    a = band(t, 27.48, 41.38, 0.55)
    if a > 0:
        shade(a)
        q = s(t, 30.32, 31.16)
        greek('μαθηματικοί', 'mathēmatikoí', 120, 632, 105, a * (1 - q))
        greek('μάθημα', 'máthēma', 120, 632, 113, a * q)
        b = s(t, 34.04, 34.7) * a
        c = s(t, 38.51, 39.2)
        line(798, 536, 798, 735, '#F3D2A1', 2, b, b * 0.75)
        tx('«Lo que se aprende»', 898, 651, 75, WHT, style='i', a=b * (1 - c), maxw=882)
        tx('matemática', 898, 657, 88, WHT, style='i', a=s(t, 39.23, 39.69) * a)
    if t > 41.03 and t < 57.59:
        blend(lambda: measureScene(t), s(t, 41.03, 41.97))
    if t > 52.1:
        blend(lambda: full('B2', clamp((t - 52.1) / 5.7), 1.32, 1.107, 0.498, 0.594, 0.5, 0.53), s(t, 52.1, 52.95))
    if t > 56.78:
        blend(lambda: full('8028', clamp((t - 56.78) / 6.03), 1.12, 1.0, 0.5, 0.52), s(t, 56.78, 57.96))


def draw(k, t):
    global ct
    surf = cr.ImageSurface(cr.FORMAT_RGB24, W, H)
    ct = cr.Context(surf)
    fo = cr.FontOptions()
    fo.set_hint_style(cr.HINT_STYLE_NONE)
    fo.set_hint_metrics(cr.HINT_METRICS_OFF)
    fo.set_antialias(cr.ANTIALIAS_GRAY)
    ct.set_font_options(fo)
    (ashot if k == 'A' else bshot)(t)
    surf.flush()
    return surf


# Consulta y revisión por fotograma. Los intervalos incluyen solo el extremo izquierdo.
def localizar(numero):
    """Devuelve (bloque, índice local) o None para material conservado del máster."""
    if not 0 <= numero < PLAN['final']:
        raise ValueError('Índice fuera del montaje ampliado')
    posicion = numero
    for letra, datos in sorted(PLAN['insertos'].items(), key=lambda item: item[1]['start']):
        inicio = datos['start']
        if posicion < inicio:
            break
        if posicion < inicio + datos['frames']:
            return letra, posicion - inicio
        posicion -= datos['frames'] - (datos['end'] - inicio)
    for nombre, bloque in PLAN['capitulos'].items():
        if any(a <= posicion < b for a, b in bloque['tramos']):
            return nombre, posicion - bloque['origen']
    return None


def tramos():
    """Recorre los cortes que cubren estas fuentes en el montaje ampliado."""
    from itertools import groupby

    def bloque(i):
        resultado = localizar(i)
        return resultado[0] if resultado else None

    for nombre, indices in groupby(range(PLAN['final']), key=bloque):
        if nombre is None:
            continue
        primero = next(indices)
        yield nombre, primero, primero + 1 + sum(1 for _ in indices), localizar(primero)[1]


def fotograma(numero):
    """Genera una superficie Cairo antes de la compresión. Se usa en un solo hilo."""
    global SHOTS, limit

    resultado = localizar(numero)
    if resultado is None:
        raise ValueError('El fotograma corresponde a material fuera del alcance de estas fuentes')
    nombre, indice = resultado
    if nombre in PLAN['insertos']:
        return draw(nombre, indice / FPS)
    origen, limit, SHOTS = scripts[nombre]
    return show((round(origen * FPS) + indice) / FPS)


def main():
    global CEL, EXTRA

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cel', type=Path, default=CEL, help='Carpeta de láminas base')
    parser.add_argument('--insertos', type=Path, default=EXTRA, help='Carpeta de A, B y sus enlaces')
    op = parser.add_mutually_exclusive_group(required=True)
    op.add_argument('--mapa', action='store_true', help='Lista los intervalos sin abrir las imágenes')
    op.add_argument('--fotograma', type=int, help='Índice en el montaje ampliado, desde cero')
    parser.add_argument('--salida', type=Path, help='Archivo PNG nuevo')
    args = parser.parse_args()
    CEL, EXTRA = args.cel, args.insertos
    if args.mapa:
        if args.salida:
            parser.error('--salida requiere --fotograma')
        print('bloque\tinicio\tfin_excluido\tprimer_indice_local')
        for fila in tramos():
            print(*fila, sep='\t')
        return
    if not args.salida or args.salida.suffix.lower() != '.png':
        parser.error('Falta --salida con extensión .png')
    try:
        superficie = fotograma(args.fotograma)
        with args.salida.open('xb') as salida:
            superficie.write_to_png(salida)
    except (OSError, ValueError, cr.Error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
