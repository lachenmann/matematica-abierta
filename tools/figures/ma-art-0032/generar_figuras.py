"""Figuras de MA-ART-0032. Python, NumPy y Matplotlib."""
import argparse
import re
from itertools import combinations, product
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
import numpy as np

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output-dir", type=Path, required=True)
OUT = parser.parse_args().output_dir
OUT.mkdir(parents=True, exist_ok=True)

def web_svg(path):
    # Matplotlib emits an unused external DTD. Serve self-contained XML.
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"<!DOCTYPE svg PUBLIC[^>]*>\n", "", svg, count=1)
    path.write_text(svg, encoding="utf-8")
PAPER, INK, MOSS, OCHRE = "#f8f4e9", "#283f3b", "#52716c", "#91472a"
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["svg.fonttype"] = "path"
plt.rcParams["svg.hashsalt"] = "MA-ART-0032"

def make_axes(x=(-1.64, 1.64), y=(-1.00, 1.00)):
    fig, ax = plt.subplots(figsize=(8.4, 5.12), layout=None, facecolor=PAPER)
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=x, ylim=y, aspect="equal")
    ax.set_axis_off()
    return fig, ax

def save(fig, stem, title, description):
    fig.savefig(OUT / (stem + ".svg"), metadata={"Title": title, "Description": description, "Date": None})
    web_svg(OUT / (stem + ".svg"))
    plt.close(fig)

# Twenty vertices, all at the same distance from the origin.
phi = (1 + np.sqrt(5.)) / 2
v = list(product((-1., 1.), repeat=3))
for a, b in product((-1., 1.), repeat=2):
    v.extend(((0., a/phi, b*phi), (b*phi, 0., a/phi), (a/phi, b*phi, 0.)))
v = np.array(v) / np.sqrt(3)
assert len(v) == 20 and len(set(map(tuple, v))) == 20
assert np.allclose(np.linalg.norm(v, axis=1), 1)

# Find the supporting planes and order the five vertices of each face.
faces = {}
for i, j, k in combinations(range(20), 3):
    n = np.cross(v[j]-v[i], v[k]-v[i])
    if np.linalg.norm(n) < 1e-9: continue
    n /= np.linalg.norm(n)
    d = v @ n - v[i] @ n
    if d.max() > 1e-9 and d.min() < -1e-9: continue
    key = tuple(map(int, np.flatnonzero(abs(d) < 1e-9)))
    if key in faces: continue
    assert len(key) == 5
    pts = v[list(key)]
    center = pts.mean(axis=0)
    if center @ n < 0: n = -n
    u = pts[0] - center
    w = np.cross(n, u)
    order = np.argsort(np.arctan2((pts-center) @ w, (pts-center) @ u))
    faces[key] = (n, tuple(key[i] for i in order))
assert len(faces) == 12
edges = {}
for n, ids in faces.values():
    for i,j in zip(ids,ids[1:]+ids[:1]):
        edges.setdefault(tuple(sorted((i,j))), []).append(n)
assert len(edges) == 30 and all(len(a) == 2 for a in edges.values())
assert np.allclose([np.linalg.norm(v[i]-v[j]) for i,j in edges], 2/(phi*np.sqrt(3)))

# Orthographic projection. Five-sided faces and the enclosing circle use
# the same projection and scale. The most frontal face is highlighted.
cam = np.array([.82, -.40, 1.15]); cam /= np.linalg.norm(cam)
u = np.cross([0.,1.,0.],cam); u /= np.linalg.norm(u)
w = np.cross(cam,u)
rho = .854
q = rho * v @ np.array([u,w]).T
front = sorted(((n @ cam, ids) for n,ids in faces.values() if n @ cam > 1e-9))
assert len(front) == 6
fig, ax = make_axes()
ax.add_patch(Circle((0,0), rho, facecolor="#f4eee0", edgecolor="#908473", linewidth=1.18))
fills = ["#eae7d9", "#e4e8dc", "#e3e6d8", "#dce5d9", "#d6e2d9", "#e4c6a5"]
for (_,ids), fill in zip(front, fills):
    ax.add_patch(Polygon(q[list(ids)], facecolor=fill, edgecolor="none"))
for (i,j), ns in edges.items():
    if max(n @ cam for n in ns) < 1e-9:
        ax.plot(*q[[i,j]].T, color="#677b73", alpha=.39, lw=.87, linestyle=(0,(2.4,3.4)))
for (i,j), ns in edges.items():
    if max(n @ cam for n in ns) > 1e-9:
        ax.plot(*q[[i,j]].T, color=INK, lw=1.48, solid_capstyle="round")
save(fig, "dodecaedro-inscrito", "Dodecaedro regular inscrito en una esfera",
     "Proyección ortogonal calculada de un dodecaedro de veinte vértices y doce caras pentagonales, con una cara destacada.")


# Figura 2. Antifairesis del lado y la diagonal.
from math import hypot, sqrt
from matplotlib.font_manager import FontProperties

root=OUT
stem='diagonal-del-cuadrado'
paper, dark, moss, ochre = '#f8f4e9', '#283f3b', '#52716c', '#91472a'
gold, muted, rule = '#9a652d', '#53635b', '#d5cec0'
serif='/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf'
sans='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
bold='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
plt.rcParams.update({'mathtext.fontset':'stix','svg.fonttype':'path','svg.hashsalt':'MA-ART-0032-F02-v3'})
fig = plt.figure(figsize=(8,7.55),facecolor=paper)
ax=fig.add_axes([0,0,1,1]); ax.set(xlim=(0,800),ylim=(755,0),aspect='equal'); ax.set_axis_off()

def write(x,y,s,size=12,color=dark,align='left',font=sans):
    ax.text(x,y,s,ha=align,va='center',color=color,fontproperties=FontProperties(fname=font,size=size))

def line(x0,y0,x1,y1,col=dark,lw=2,ls='-',cap='butt'):
    ax.plot((x0,x1),(y0,y1),c=col,lw=lw,linestyle=ls,solid_capstyle=cap)

def mark(x,y,col=dark,weight=1.42,length=13):
    line(x,y-length/2,x,y+length/2,col,weight)

def key(x,y,label,col=dark):
    ax.scatter([x+8],[y],s=26,c=col,zorder=4)
    write(x+25,y,label,13,col)

def segments(origin,y,parts):
    x=origin
    for length,col in parts:
        line(x,y,x+length,y,col,2.5)
        x+=length
    positions=[origin]
    for length,_ in parts: positions.append(positions[-1]+length)
    for j,x in enumerate(positions):
        col=parts[0 if j==0 else j-1][1]
        mark(x,y,col)
    return positions

# One scale for square and segments, including both displayed remainders.
s=222.0
d=hypot(s,s)
r=d-s
t=s-2*r
assert 0 < t < r < s < d
assert 2*r < s < 3*r
assert abs((s+r)-d)<1e-10 and abs((r+r+t)-s)<1e-10
a,b=106,29
ax.add_patch(Rectangle((a,b),s,s,facecolor='#e5ece0',edgecolor=dark,linewidth=1.7))
ax.add_patch(Polygon([(a,b+s),(a+s,b+s),(a+s,b)],facecolor='#f0e6d2',alpha=.76,edgecolor='none'))
line(a,b+s,a+s,b+s,dark,1.8)
line(a+s,b+s,a+s,b,dark,1.8)
line(a,b+s,a+s,b,ochre,2.22)
ax.scatter([a,a+s],[b+s,b],s=12,c=dark,zorder=4)
key(410,107,'lado',dark)
key(410,151,'diagonal',ochre)
write(410,206,r'En notación moderna, $1$ y $\sqrt{2}$.',13,muted,font=serif)

line(76,280,727,280,rule,.65)
start=347
# The upper pair makes the comparison visible, while the colored cells below
# lay successive copies of a segment edge-to-edge on the same length scale.
write(76,313,'1. Llevar el lado sobre la diagonal',15,font=bold)
write(81,346,'Diagonal',12,ochre)
write(81,377,'Lado y sobrante',12)
line(start+s,360,start+s,410,rule,.8,(0,(2,2)))
segments(start,346,[(d,ochre)])
p=segments(start,377,[(s,dark),(r,gold)])
write((p[0]+p[1])/2,400,'lado',12,dark,'center')
write((p[1]+p[2])/2,400,'sobrante',12,gold,'center')

line(76,430,727,430,rule,.65)
write(76,463,'2. Llevar el sobrante sobre el lado',15,font=bold)
write(81,496,'Lado',12)
write(81,527,'Dos copias y sobrante',12)
segments(start,496,[(s,dark)])
p=segments(start,527,[(r,gold),(r,gold),(t,moss)])
write((p[0]+p[1])/2,551,'copia',12,gold,'center')
write((p[1]+p[2])/2,551,'copia',12,gold,'center')
line((p[2]+p[3])/2,537,p[3]+22,556,moss,.85)
write(p[3]+27,557,'nuevo sobrante',12,moss)

# If q = sqrt(2)-1, then q*q + 2*q = 1. Consequently the successive
# remainders have lengths s*q, s*q*q, s*q*q*q, and so on.
u=r-2*t
q=sqrt(2)-1
assert 0<u<t<r and abs((u/s)-q**3)<1e-12
residue='#735879'
line(76,581,727,581,rule,.65)
write(76,612,'3. Llevar el nuevo sobrante sobre el anterior',15,font=bold)
write(81,646,'Sobrante anterior',12,gold)
write(81,677,'Dos copias y sobrante',12)
segments(start,646,[(r,gold)])
p=segments(start,677,[(t,moss),(t,moss),(u,residue)])
last=(p[2]+p[3])/2
line(last,685,p[3]+22,700,residue,.85)
write(p[3]+27,701,'nuevo sobrante',12,residue)
write(start+r/2,723,r'$\ldots$',23,muted,'center')

description='Cuadrado y segmentos a la misma escala. El lado cabe una vez en la diagonal. El primer sobrante cabe dos veces en el lado, y el siguiente cabe dos veces en el anterior. Los puntos suspensivos indican que la comparación continúa con los sobrantes.' 
fig.savefig(root/(stem+'.svg'),metadata={'Title':'El lado, la diagonal y la búsqueda de una medida común','Description':description,'Date':None})
web_svg(root / (stem+'.svg'))
