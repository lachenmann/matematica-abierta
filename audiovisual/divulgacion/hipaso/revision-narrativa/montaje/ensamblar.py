"""Aclara la tumba, inserta la conclusión de Hipaso y actualiza la firma de MA.

Las marcas de T, C y F se refieren a la edición ampliada, a 24 fps.
El montaje escribe un máster con subtítulos y capítulos y una copia con las
pistas de video y audio para YouTube. No realiza ninguna operación de red.
"""
from __future__ import annotations

import argparse
from contextlib import ExitStack
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess as sp
from tempfile import TemporaryDirectory
from typing import NamedTuple

import av
import numpy as np


AQUI = Path(__file__).resolve().parent
BASE = AQUI.parent / 'medios/Hipaso-MA-Edicion-ampliada.mp4'
EDICION = AQUI.parent / 'insertos'
FPS = 24
MUESTRAS = 2000
FOTOGRAMAS = 39415
BLOQUE = 1024
PASO = 512
RELOJ = [Fraction(1, 12288), Fraction(1, 48000)]
ESCALAS = ['-video_track_timescale', '12288', '-movie_timescale', '48000',
           '-use_editlist', '0', '-movflags', '+faststart+negative_cts_offsets']
FF = ['ffmpeg', '-nostdin', '-hide_banner', '-y', '-v', 'error', '-xerror']


def ff(*args):
    sp.run([*FF, *args], check=True)


def info(archivo):
    return json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams',
                                       '-show_chapters', '-of', 'json', archivo]))


def decir(*args):
    print(*args, flush=True)


class Paquete(NamedTuple):
    fuente: Path
    pos: int
    longitud: int
    pts: int
    dts: int
    duracion: int
    clave: bool

    def desplazar(self, cantidad):
        return self._replace(pts=self.pts + cantidad, dts=self.dts + cantidad)


def leer(archivo, tipos):
    """Enumera paquetes de una o dos pistas en el orden de decodificación."""
    cfg = {}
    pistas = {i: [] for i in tipos}
    with av.open(str(archivo)) as entrada:
        seleccion = []
        for i in tipos:
            pista = (entrada.streams.audio if i else entrada.streams.video)[0]
            assert pista.time_base == RELOJ[i] and pista.start_time == 0, (archivo, pista)
            if i == 0:
                assert (pista.width, pista.height, pista.average_rate) == (1920, 1080, FPS)
                assert pista.codec_context.name == 'h264'
            else:
                assert (pista.sample_rate, pista.channels, pista.codec_context.name) == (48000, 2, 'aac')
            cfg[i] = pista.codec_context.extradata
            seleccion.append(pista)
        for p in entrada.demux(*seleccion):
            if p.pts is None:
                continue
            i = int(p.stream.type == 'audio')
            n = len(pistas[i])
            if i:
                assert p.pts == p.dts == n * BLOQUE and 0 < p.duration <= BLOQUE, (p.pts, p.dts, n, p.duration)
            else:
                assert p.pts % PASO == 0 and p.duration == PASO
                assert p.dts == (n - 2) * PASO, (archivo, p.dts, (n - 2) * PASO)
            pistas[i].append(Paquete(archivo, p.pos, p.size, p.pts, p.dts, p.duration, p.is_keyframe))
    for i in tipos:
        serie = pistas[i]
        assert serie and serie[0].clave
        if i == 0:
            assert sorted(p.pts // PASO for p in serie) == list(range(len(serie)))
    return cfg, pistas


def video_inserto(fichero, avc, n):
    cfg, pistas = leer(fichero, [0])
    # Las acuarelas se convirtieron de RGB a BT.709. En algunos archivos
    # x264 dejó sin especificar primarias y transferencia. Mantener el VUI
    # explícito del original solo cuando esa sea la única diferencia.
    if cfg[0] != avc:
        assert info(fichero)['streams'][0]['color_space'] == 'bt709'
        esperado = cfg[0].replace(bytes.fromhex('5a810100a0'), bytes.fromhex('5a808080a0'))
        assert esperado == avc, (fichero, cfg[0].hex(), avc.hex())
    assert len(pistas[0]) == n, (fichero, n, len(pistas[0]))
    return pistas[0]


def reanudar(original, corte, limite, destino):
    """Solo el final del GOP que no puede decodificarse por separado."""
    inicio = f'{corte / FPS:.9f}'
    n = limite - corte
    ff('-ss', inicio, '-threads', '3', '-i', original, '-map', '0:v:0',
       '-filter_threads', '1', '-vf', 'setsar=1,settb=1/24,setpts=N',
       '-map_metadata', '-1', '-map_chapters', '-1', '-c:v', 'libx264',
       '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
       '-color_trc', 'bt709', '-color_range', 'tv', '-r', '24', '-fps_mode:v', 'cfr',
       '-video_track_timescale', '12288', '-preset', 'veryfast', '-threads:v', '4',
       '-crf', '15', '-x264-params', 'qpmax=1', '-g', '96', '-frames:v', str(n), destino)
    comparar = ('[0:v]trim=end_frame=%d,setpts=PTS-STARTPTS,split=2[ref1][ref2];'
                '[1:v]setpts=PTS-STARTPTS,split=2[test1][test2];'
                '[test1][ref1]psnr=shortest=1[ps];[test2][ref2]ssim=shortest=1[ss]' % n)
    prueba = sp.run([*FF, '-v', 'info', '-ss', inicio, '-threads', '3', '-i', original,
                     '-threads', '3', '-i', destino, '-filter_complex_threads', '2',
                     '-filter_complex', comparar, '-map', '[ps]', '-map', '[ss]',
                     '-f', 'null', '-'], stderr=sp.PIPE, check=True, text=True)
    psnr = float(re.search(r'PSNR .*average:([0-9.]+)', prueba.stderr)[1])
    ssim = float(re.search(r'SSIM .*All:([0-9.]+)', prueba.stderr)[1])
    decir('Empalme de', n, 'fotogramas. PSNR', psnr, 'dB. SSIM', ssim)
    assert psnr > 60 and ssim > 0.999


def intercalar_imagen(original, carpeta, temporal, cfg, vista, plan):
    cursor = 0
    salida = []
    ajenos = 0
    for clave in ['T', 'C', 'F']:
        corte = plan[clave]
        a, b, n = corte['start'], corte['end'], corte['frames']
        assert cursor <= a <= b < len(vista) and n > 0
        # En cada corte, todos los cuadros B anteriores están completos y no
        # necesitan referencias posteriores. El primer cuadro nuevo es IDR.
        assert max(p.pts for p in vista[cursor:a]) == (a - 1) * PASO
        salto = (len(salida) - cursor) * PASO
        salida.extend(p.desplazar(salto) for p in vista[cursor:a])
        nuevo = video_inserto(carpeta / (clave + '.mp4'), cfg[0], n)
        escala = len(salida) * PASO
        salida.extend(p.desplazar(escala) for p in nuevo)
        cursor = next(i for i in range(b, len(vista)) if vista[i].clave)
        ajenos += cursor - a
        decir(clave, f'[{a}, {b}) por {n} imágenes. Reanudación en {cursor}.')
        if cursor > b:
            assert clave == 'C'
            puente = temporal / 'empalme.mp4'
            reanudar(original, b, cursor, puente)
            puente_v = video_inserto(puente, cfg[0], cursor - b)
            escala = len(salida) * PASO
            salida.extend(p.desplazar(escala) for p in puente_v)
    salto = (len(salida) - cursor) * PASO
    salida.extend(p.desplazar(salto) for p in vista[cursor:])
    assert sorted(p.pts // PASO for p in salida) == list(range(len(salida)))
    assert all(p.dts == (i - 2) * PASO for i, p in enumerate(salida))
    conservados = sum(p.fuente == original for p in salida)
    assert conservados == FOTOGRAMAS - ajenos
    decir('Imagen original conservada sin recodificar', conservados, 'fotogramas.')
    return salida


def preparar_audio(carpeta, temporal, cfg, clave, cambio):
    """Solo corta AAC en tramas completas, en el silencio de ambas pistas."""
    a, b, n = cambio['start'], cambio['end'], cambio['frames']
    origen = carpeta / (clave + '.wav')
    wav = info(origen)['streams'][0]
    muestras = n * MUESTRAS
    assert (wav['channels'], wav['sample_rate'], wav['duration_ts']) == (1, '48000', muestras), wav
    neto = (n - (b - a)) * MUESTRAS
    assert neto % BLOQUE == 0, 'El incremento debe ser múltiplo de 64 fotogramas'
    # Para la sustitución T se quitan solo tramas AAC enteramente interiores.
    # Para C se mantiene cada paquete antiguo. Alinear la voz al fotograma
    # ajustando menos de una trama de silencio de las tomas nuevas.
    pos = (a * MUESTRAS + BLOQUE - 1) // BLOQUE
    fin = b * MUESTRAS // BLOQUE if b > a else pos
    delta = pos * BLOQUE - a * MUESTRAS
    largo = (fin - pos) * BLOQUE + neto
    assert abs(largo + delta - muestras) < BLOQUE
    primer = np.frombuffer(sp.check_output([*FF, '-i', origen, '-t', '0.025',
                                             '-f', 'f32le', '-']), dtype='<f4')
    assert np.max(np.abs(primer[:max(1, delta)])) < 0.003, f'Falta silencio antes de {clave}'
    destino = temporal / (clave + '.m4a')
    filtro = (f'atrim=start_sample={delta},asetpts=PTS-STARTPTS,pan=stereo|c0=c0|c1=c0,'
              f'apad=whole_len={largo},atrim=end_sample={largo}')
    ff('-i', origen, '-map', '0:a:0', '-af', filtro, '-c:a', 'aac', '-profile:a', 'aac_low',
       '-b:a', '256k', '-ar', '48000', '-ac', '2', '-bsf:a', "noise=drop='lt(pts,0)'",
       '-use_editlist', '0', '-movie_timescale', '48000', destino)
    cab, ins = leer(destino, [1])
    assert cab[1] == cfg[1] and len(ins[1]) == largo // BLOQUE
    assert all(p.duracion == BLOQUE for p in ins[1])
    decir(clave, 'AAC original reemplazado', fin-pos, 'paquetes. Nuevos', len(ins[1]),
          'paquetes. Compensación de silencio', delta, 'muestras.')
    return pos, fin, ins[1]


def intercalar_audio(carpeta, temporal, cfg, pista, plan, total):
    cursor = 0
    nuevos = []
    retirados = 0
    for clave in ['T', 'C']:
        a, b, entrada = preparar_audio(carpeta, temporal, cfg, clave, plan[clave])
        retirados += b - a
        salto = (len(nuevos) - cursor) * BLOQUE
        nuevos.extend(p.desplazar(salto) for p in pista[cursor:a])
        reloj = len(nuevos) * BLOQUE
        nuevos.extend(p.desplazar(reloj) for p in entrada)
        cursor = b
    salto = (len(nuevos) - cursor) * BLOQUE
    nuevos.extend(p.desplazar(salto) for p in pista[cursor:])
    assert nuevos[-1].pts + nuevos[-1].duracion == total * MUESTRAS
    decir('Audio original conservado sin recodificar', len(pista) - retirados, 'paquetes AAC.')
    return nuevos


def escribir(original, pistas, destino):
    """Copia los bytes de cada paquete con su reloj de salida."""
    opciones = {'video_track_timescale': '12288', 'movie_timescale': '48000',
                'use_editlist': '0', 'movflags': '+negative_cts_offsets'}
    with ExitStack() as recursos:
        src = recursos.enter_context(av.open(str(original)))
        origenes = {p.fuente for serie in pistas for p in serie}
        handles = {f: recursos.enter_context(f.open('rb')) for f in origenes}
        salida = recursos.enter_context(av.open(str(destino), 'w', format='mp4', options=opciones))
        for i in range(2):
            salida.add_stream_from_template(src.streams[i]).time_base = RELOJ[i]
        orden = [(p.dts * (48000 if i == 0 else 12288), i, p) for i, serie in enumerate(pistas) for p in serie]
        for _, i, p in sorted(orden):
            fp = handles[p.fuente]
            fp.seek(p.pos)
            q = av.Packet(fp.read(p.longitud))
            q.stream, q.time_base = salida.streams[i], RELOJ[i]
            q.pts, q.dts, q.duration, q.is_keyframe = p.pts, p.dts, p.duracion, p.clave
            salida.mux(q)


def verificar(archivo, cfg, pistas, carpeta, master):
    """Comprueba bytes y marcas de tiempo contra las fuentes, en ambas entregas."""
    n = len(pistas[0])
    conf = info(archivo)
    v, a = conf['streams'][:2]
    assert v['duration_ts'] == n * PASO and a['duration_ts'] == n * MUESTRAS
    assert v['start_pts'] == a['start_pts'] == 0
    assert (v['codec_name'], v['pix_fmt'], v['profile']) == ('h264', 'yuv420p', 'High')
    assert all(v[k] == 'bt709' for k in ('color_space', 'color_primaries', 'color_transfer'))
    assert (a['codec_name'], a['profile'], a['sample_rate'], a['channels']) == ('aac', 'LC', '48000', 2)
    if master:
        sub = conf['streams'][2]
        assert sub['codec_name'] == 'mov_text' and sub['tags']['language'] == 'spa'
        srt = sp.check_output([*FF, '-i', archivo, '-map', '0:s:0', '-f', 'srt', '-']).decode()
        assert srt.strip().splitlines() == (carpeta / 'final.srt').read_text().strip().splitlines()
        secciones = (carpeta / 'indices.txt').read_text().split('[CHAPTER]')[1:]
        assert len(secciones) == len(conf['chapters']) > 0
        for elem, cap in zip(secciones, conf['chapters']):
            campos = dict(linea.split('=', 1) for linea in elem.strip().splitlines() if '=' in linea)
            assert cap['tags']['title'] == campos['title']
            for campo in ['start', 'end']:
                esperado = int(campos[campo.upper()]) * Fraction(campos['TIMEBASE'])
                assert abs(float(cap[campo + '_time']) - esperado) < 0.0011
        assert abs(float(conf['chapters'][-1]['end_time']) - n / FPS) < 0.0011
        decir(len(secciones), 'capítulos y', srt.count(' --> '), 'subtítulos comprobados.')
    else:
        assert len(conf['streams']) == 2 and not conf['chapters']
    with archivo.open('rb') as fp:
        cab = fp.read(4 * 1024**2)
        assert cab.index(b'moov') < cab.index(b'mdat') and b'elst' not in cab[:cab.index(b'mdat')]
    with ExitStack() as recursos:
        origenes = {p.fuente for serie in pistas for p in serie}
        handles = {f: recursos.enter_context(f.open('rb')) for f in origenes}
        con = recursos.enter_context(av.open(str(archivo)))
        for i in (0, 1):
            assert con.streams[i].time_base == RELOJ[i] and con.streams[i].codec_context.extradata == cfg[i]
        indice = [0, 0]
        for q in con.demux(video=0, audio=0):
            if q.pts is None:
                continue
            i = q.stream.index
            ref = pistas[i][indice[i]]
            obs = q.pts, q.dts, q.duration, q.is_keyframe, q.size
            esp = ref.pts, ref.dts, ref.duracion, ref.clave, ref.longitud
            assert obs == esp, (archivo.name, i, indice[i], obs, esp)
            fp = handles[ref.fuente]
            fp.seek(ref.pos)
            assert fp.read(ref.longitud) == bytes(q), (archivo.name, i, indice[i])
            indice[i] += 1
        assert indice == list(map(len, pistas))
    decir(archivo.name, 'contiene exactamente los', indice, 'paquetes previstos de imagen y sonido.')


def comprobar_audio(original, pelicula, carpeta, plan):
    """Contrasta la señal decodificada alrededor de los dos empalmes y la nueva toma."""
    def muestra(path, inicio, cantidad):
        cmd = [*FF, '-ss', f'{inicio / 48000:.12f}', '-i', path, '-map', '0:a:0',
               '-af', f'atrim=end_sample={cantidad}', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-']
        datos = np.frombuffer(sp.check_output(cmd), dtype='<f4')
        assert len(datos) == cantidad, (path, len(datos), cantidad)
        return datos.astype(np.float64)
    def correlacion(x, y):
        return (x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum())
    margen = 2 * 48000
    salto = 0
    for clave in ['T', 'C']:
        cambio = plan[clave]
        a, b = cambio['start'] * MUESTRAS, cambio['end'] * MUESTRAS
        largo = cambio['frames'] * MUESTRAS
        antes = muestra(original, a - margen, margen)
        tras = muestra(original, b, margen)
        nuevo = muestra(pelicula, a + salto - margen, largo + margen * 2)
        toma = muestra(carpeta / (clave + '.wav'), 0, largo)
        coef = [correlacion(antes, nuevo[:margen]),
                correlacion(toma, nuevo[margen:-margen]),
                correlacion(tras, nuevo[-margen:])]
        decir(clave, 'correlación de audio al entrar, en la nueva toma y al salir',
              [round(float(x), 8) for x in coef])
        assert min(coef) > 0.998
        for i in [margen, margen+largo]:
            pico = max(abs(nuevo[i-1200:i+1200]))
            decir('Pico de empalme en ±25 ms', round(float(20 * np.log10(pico + 1e-12)), 1), 'dBFS')
            assert pico < 0.01, 'Falta silencio en el empalme'
        salto += largo - (b - a)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--original', type=Path, default=BASE)
    parser.add_argument('--insertos', type=Path, default=EDICION)
    parser.add_argument('--destino', type=Path, default=AQUI)
    parser.add_argument('--decodificar', action='store_true', help='Decodifica la película completa')
    opt = parser.parse_args()
    if not __debug__:
        parser.error('Activar las comprobaciones de Python')
    original, carpeta, destino = opt.original, opt.insertos, opt.destino
    destino.mkdir(parents=True, exist_ok=True)
    plan = json.loads((carpeta / 'plan.json').read_text())
    assert plan['C']['start'] == plan['C']['end']
    assert plan['F']['frames'] == plan['F']['end'] - plan['F']['start']
    assert all((plan[k]['frames'] - plan[k]['end'] + plan[k]['start']) % 64 == 0 for k in plan)
    cfg, clips = leer(original, [0, 1])
    assert len(clips[0]) == FOTOGRAMAS
    assert clips[1][-1].pts + clips[1][-1].duracion == FOTOGRAMAS * MUESTRAS
    with TemporaryDirectory(dir=destino, prefix='.armar-') as tmp:
        t = Path(tmp)
        imagen = intercalar_imagen(original, carpeta, t, cfg, clips[0], plan)
        audio = intercalar_audio(carpeta, t, cfg, clips[1], plan, len(imagen))
        pistas = [imagen, audio]
        base = t / 'pistas.mp4'
        escribir(original, pistas, base)
        master = t / 'Hipaso-MA-Conclusion.mp4'
        subida = t / 'Hipaso-MA-Conclusion-YouTube.mp4'
        ff('-i', base, '-i', carpeta/'final.srt', '-f', 'ffmetadata', '-i', carpeta/'indices.txt',
           '-map', '0:v:0', '-map', '0:a:0', '-map', '1:s:0', '-map_metadata', '2',
           '-map_chapters', '2', '-c:v', 'copy', '-c:a', 'copy', '-c:s', 'mov_text',
           '-metadata:s:a:0', 'language=spa', '-metadata:s:s:0', 'language=spa',
           '-metadata:s:s:0', 'handler_name=Español', '-disposition:s:0', '0', *ESCALAS, master)
        verificar(master, cfg, pistas, carpeta, True)
        comprobar_audio(original, master, carpeta, plan)
        if opt.decodificar:
            ff('-threads', '5', '-i', master, '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-')
        ff('-i', master, '-map', '0:v:0', '-map', '0:a:0', '-map_metadata', '0',
           '-map_chapters', '-1', '-c', 'copy', '-sn', '-dn', *ESCALAS, subida)
        verificar(subida, cfg, pistas, carpeta, False)
        for p in [master, subida]:
            assert (destino/p.name).resolve() != original.resolve()
            with p.open('rb') as fp:
                huella = hashlib.file_digest(fp, 'sha256').hexdigest()
            decir(p.name, p.stat().st_size, huella)
            p.replace(destino/p.name)
    decir('OK', len(imagen), 'fotogramas,', round(len(imagen) / FPS, 6), 's.')


if __name__ == '__main__':
    main()
