"""Hipaso. La tumba y la recapitulación. Cargar desde una copia del proyecto."""
from pathlib import Path
import sys, json, os, subprocess as sp
import cairo as cr
import numpy as np
from math import pi, sin
from functools import lru_cache
here=Path(__file__).resolve().parent
root=here.parent/'medios'
src=Path(os.getenv('HIPASO_FUENTES',here.parents[1]))
sys.path.insert(0,str(src/'cinematicas'))
sys.path.insert(0,str(src/'manim/film/poliedro'))
import escenas as e
from escenas import W,H,P,I,A,T,C,X,G,WHT,PALE,IVORY,SEPIA,D,blend,band,pane,full,place,dust,glint,bg,grad,mid,tx,line,label,write,s,clamp,interp,sea,pen,shade,greek,srcLabel,birds
import film5 as g
dest=here.parent/'insertos'
plan=json.loads((dest/'plan.json').read_text())
# La cámara de Manim escribe BGR. El contexto final de Cairo recibe RGB.
g.rgb=lambda q:tuple(int(q[i:i+2],16)/255 for i in (1,3,5))
g.mix=lambda c,d,f:g.color([(1-f)*a+f*b for a,b in zip(g.rgb(c),g.rgb(d))])
@lru_cache(14)
def cel(k):
    if k.isnumeric():
        p=root/'enlaces'
    elif k.startswith(('A','B')):
        p=Path(os.getenv('HIPASO_INSERTOS',root/'ampliacion'))
    else:
        p=Path(os.getenv('HIPASO_CEL',root/'acuarelas'))
    return cr.ImageSurface.create_from_png(str(p/(k+'.png')))
e.pic=cel

def tumba(t):
    if t<2.0:
        full('8348',clamp(t/2.1),1,1.012)
    if t<14:
        pane('patio2',t,.5,13.7,1.23,1.044,.471,.525,.5,.48,1.48)
        glint(t,617,821,1350,1918,.28)
        a=band(t,5.73,12.79,.85)
        if a:
            grad(0,140,0,859,[(0,'#FDEAD1',0),(.44,'#FDEAD1',.58*a),(.94,'#FDEAD1',0)])
            mid('Una tumba simbólica',465,87,I,a,'i',x=998)
            pen(1035,496,313,s(t,9.91,11.4),SEPIA,a*.79)
    if 12.05<t<23.9:
        def fuente():
            sea()
            label('Jámblico   /   Vida pitagórica   ·   § 246',120,120,1,X,31)
            place('img01',190,211,1540)
            pen(1252,550,63,s(t,18.38,19.86),A)
            mid('«como si»',825,106,C,s(t,19.69,20.84),'i')
        blend(fuente,s(t,12.18,13.66))
    if 22.4<t<31.43:
        def asiento():
            full('patio3',clamp((t-22.4)/9.4),1.018,1.13,.5,.5,.555,.53)
            dust(t,.72)
            grad(0,0,1160,0,[(0,IVORY,.74),(.62,IVORY,.53),(1,IVORY,0)])
            for j,(tm,q) in enumerate([(23.44,'«como si aquel que había'),(24.91,'sido su compañero hubiese'),(26.54,'abandonado la vida'),(27.58,'entre los hombres».')]):
                write(q,t,tm,112,361+j*99,59,SEPIA if j==0 else I,'i',maxw=879)
        blend(asiento,s(t,22.4,23.8))
    if 30.09<t<37.5:
        pane('aprende2',t,30.09,7.6,1.21,1.024,.48,.55,.5,.5,1.21)
    if 35.9<t<42.6:
        pane('A3',t,35.9,6.9,1.03,1.146,.5,.5,.56,.51,1.38)
    if 40.79<t<49.99:
        pane('patio3',t,40.79,9.22,1.206,1.021,.62,.57,.5,.5,1.67)
        a=band(t,43.71,49.06,.73)
        if a:
            grad(0,0,1170,0,[(0,IVORY,.56*a),(.52,IVORY,.31*a),(1,IVORY,0)])
            tx('Para sus compañeros,',116,458,66,I,style='i',a=a,maxw=910)
            tx('era como si hubiese muerto.',116,568,69,SEPIA,style='i',a=band(t,46.04,49.06,.72),maxw=1048)
    if t>48.1:
        pane('patio2',t,48.1,6.12,1.131,1.014,.463,.53,.5,.5,1.65)
        place('8899',0,0,W,H,s(t,53.99,54.91))

def testimonios(t):
    bg(P)
    label('Jámblico    /    Sobre la vida pitagórica',122,135,1,T,33)
    line(123,187,1798,187,G,1.75,s(t,7.14,8.66),.5)
    left=960-454*s(t,15.77,17.7)
    mid('§ 88',277,45,T,1,'',left,300,'Inter')
    mid('Hipaso',378,76,I,s(t,7.6,8.32),'',left)
    alpha=s(t,9.01,10.23)
    if alpha:
        g.ctx=e.ct
        g.t=t
        g.dodeca(left,598,176,g.orientation(19+4*(t-10),43+11*(t-10),-17+1.4*(t-10)),alpha,one=band(t,12.9,17.64,1.2),light=True)
    mid('El dodecaedro regular',856,53,SEPIA,s(t,12.55,13.44),'i',left,775)
    a=s(t,16.46,17.87)
    if a:
        line(960,266,960,883,G,1.6,s(t,17,18.5),a*.38)
        right=1414
        mid('§ 246',277,45,T,a,'',right,300,'Inter')
        def otro():
            place('patio2',right-300,447,600,307,z=1.18-.09*s(t,17.45,25.77),anchor=(.47,.55))
        blend(otro,a)
        mid('La inconmensurabilidad',856,53,SEPIA,s(t,19.63,20.68),'i',right,794)
        line(right-214,359,right+214,359,G,2.1,1,a*(1-s(t,24.26,24.85))*.68,(13,14))
        mid('Sin nombre',378,74,I,s(t,24.38,25.35),'',right)
        pen(right-188,402,378,s(t,25.10,26.25),A,.72)
def conclusion(t):
    if t<1.67:full('37526',0,1,1)
    if t<8.32:
        pane('espuma3',t,.03,9,1.167,1.022,.5,.55,.5,.5,1.58)
        glint(t,815,1008,66,1719,.42*s(t,.86,2))
        a=band(t,2.29,7.29,.64)
        if a:
            grad(0,0,1255,0,[(0,IVORY,.83*a),(.72,IVORY,.62*a),(1,IVORY,0)])
            tx('¿Cuál habría sido el',121,445,78,I,style='i',a=a)
            tx('crimen de Hipaso?',121,555,87,SEPIA,style='i',a=a)
    if 6.9<t<28.3:blend(lambda:testimonios(t),s(t,6.94,8.19))
    if 26.33<t<34.78:
        pane('patio1',t,26.33,9.1,1.058,1.2,.507,.5,.47,.53,1.52)
    if 33.1<t<40.14:
        pane('B3',t,33.1,7.2,1.146,1.027,.49,.55,.50,.49,1.47)
    if 38.16<t<47.81:
        pane('relato0',t,38.16,9.9,1.035,1.22,.48,.5,.55,.6,1.53)
    if 46.05<t<57.0:
        pane('A1',t,46.05,11.14,1.19,1.022,.57,.48,.5,.5,1.47)
        a=band(t,48.64,55.89,.66)
        if a:
            shade(a)
            srcLabel(122,466,'Jámblico   /   Vida pitagórica   ·   § 246',a)
            tx('«a quienes no eran dignos',121,609,76,WHT,style='i',a=a)
            r=s(t,52.0,52.89)
            tx('de participar de las enseñanzas».',121,714,76,WHT,style='i',a=a*r,maxw=1612)
            pen(166,635,287,s(t,51.89,53.04),'#F6C67F',a)
    if 55.28<t<60.08:
        pane('A2',t,55.28,5,1.036,1.14,.5,.5,.47,.51,1.56)
    if t>58.65:
        pane('A3',t,58.65,5.6,1.124,1.016,.53,.47,.5,.5,1.25)
        a=band(t,59.24,63.47,.61)
        if a:
            shade(a)
            greek('ἐσωτερικοί','esōterikoí',120,636,108,a)
            q=s(t,61.23,62.05)*a
            line(928,544,928,737,'#F3D2A1',2,1,q*.75)
            tx('«Los de dentro»',1011,662,69,WHT,style='i',a=q)
        place('37526',0,0,W,H,s(t,62.79,63.95))

def dibujo(k,i):
    surf=cr.ImageSurface(cr.FORMAT_RGB24,W,H)
    e.ct=cr.Context(surf)
    opt=cr.FontOptions()
    opt.set_hint_style(cr.HINT_STYLE_NONE)
    opt.set_hint_metrics(cr.HINT_METRICS_OFF)
    opt.set_antialias(cr.ANTIALIAS_GRAY)
    e.ct.set_font_options(opt)
    (tumba if k=='T' else conclusion)(i/24)
    surf.flush()
    return surf

def render(k):
    cmd=['ffmpeg','-v','error','-nostdin','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr0','-r','24','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-g','96','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-r','24','-video_track_timescale','12288',dest/(k+'.mp4')]
    proc=sp.Popen(cmd,stdin=sp.PIPE)
    for i in range(plan[k]['frames']):
        imagen=dibujo(k,i)
        proc.stdin.write(imagen.get_data())
        if i%240==0:print(k,i,flush=True)
    proc.stdin.close()
    assert not proc.wait()

if __name__=='__main__':
    for k in sys.argv[1:]:
        if k=='test':
            for v,ts in [('T',[.5,3.5,10.8,15,21.5,27.98,31.9,38,42.5,47.6,51.2,54.83]),('C',[4.8,8.52,14,17.9,22,26.24,28.6,35,44,50,54,57.9,62.4,63.9])]:
                for t in ts:
                    fn=here.parent/'control'/('%s-%05.2f.png'%(v,t))
                    fn.parent.mkdir(exist_ok=True)
                    dibujo(v,round(24*t)).write_to_png(str(fn))
        else:render(k)
