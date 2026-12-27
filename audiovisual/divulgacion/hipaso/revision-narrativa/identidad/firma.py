"""Genera F.mp4 con la firma de Hipaso y su A final. No modifica los originales."""
from pathlib import Path
import hashlib
import argparse
import importlib.util
import subprocess
import tempfile
import shutil

INICIO, FIN = 39018, 39271
PRIMERO, ULTIMO = 39070, 39190
AQUI = Path(__file__).resolve().parent


def render(base, modulo, destino):
    spec = importlib.util.spec_from_file_location("cine", modulo)
    cine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cine)
    if cine.PLAN["fps"] != 24 or cine.PLAN["final"] != 39415:
        raise ValueError("Se requiere el plan de la edición ampliada")
    if destino.exists():
        raise FileExistsError(destino)
    if not base.is_file():
        raise FileNotFoundError(base)
    salida = destino.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        cine.CEL = tmp
        subprocess.run(["cairosvg", "-s", "1.5", str(AQUI / "ma-firma.svg"), "-o", str(tmp / "logo.png")], check=True)
        huella = hashlib.sha256((tmp / "logo.png").read_bytes()).hexdigest()
        if huella != "cb846fd47aaab322268cbca295afaf8bbcee65c21a7caffc0c4984ad39c8a530":
            raise ValueError("La firma cambió. Revisar CairoSVG 2.9.1 y Noto Serif Bold antes de montar.")
        _, cine.limit, cine.SHOTS = cine.scripts["12"]
        # Fuente de tiempo de la firma anterior a la conclusión.
        ajuste = 168 + 120 + sum(f["frames"] - f["end"] + f["start"] for f in cine.PLAN["insertos"].values())
        # Se integra solo la región que contiene la letra final, durante su aparición.
        # Los planos limítrofes se toman del máster para respetar su composición.
        filtros = (
            "[0:v:0]settb=1/24,setpts=N[base];"
            "[1:v:0]crop=100:118:1522:432,"
            "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,"
            f"settb=1/24,setpts=N+{PRIMERO-INICIO}[firma];"
            "[base][firma]overlay=1522:432:repeatlast=0:eof_action=pass:"
            f"enable='between(n,{PRIMERO-INICIO},{ULTIMO-INICIO})',setsar=1[v]"
        )
        cmd = ["ffmpeg", "-v", "error", "-nostdin", "-n",
               "-ss", str(INICIO / 24), "-threads", "2", "-i", str(base),
               "-f", "rawvideo", "-s", "1920x1080", "-pix_fmt", "bgr0", "-r", "24", "-i", "-",
               "-filter_complex_threads", "1", "-filter_complex", filtros,
               "-map", "[v]", "-map_metadata", "-1", "-map_chapters", "-1",
               "-frames:v", str(FIN - INICIO), "-an", "-dn", "-sn",
               "-c:v", "libx264", "-threads:v", "4", "-preset", "veryfast", "-crf", "15", "-g", "96",
               "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
               "-color_trc", "bt709", "-color_range", "tv", "-r", "24", "-fps_mode:v", "cfr",
               "-force_key_frames", "3.625,6.541666667", "-video_track_timescale", "12288",
               str(tmp / "F.mp4")]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
            for numero in range(PRIMERO, ULTIMO + 1):
                superficie = cine.show((numero - ajuste) / 24)
                proc.stdin.write(superficie.get_data())
            proc.stdin.close()
            if proc.wait():
                raise subprocess.CalledProcessError(proc.returncode, cmd)
        shutil.copyfile(tmp / "F.mp4", salida)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path, help="Hipaso-MA-Edicion-ampliada.mp4")
    parser.add_argument("modulo", type=Path, help="cinematicas/escenas.py junto al plan.json de la edición ampliada")
    parser.add_argument("destino", type=Path, help="Nombre del archivo nuevo, por ejemplo F.mp4")
    args = parser.parse_args()
    render(args.base, args.modulo, args.destino)
