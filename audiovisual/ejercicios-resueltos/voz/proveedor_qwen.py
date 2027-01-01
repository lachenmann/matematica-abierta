"""Perfil oficial de los ejercicios y acceso al prompt fijo de Qwen Base."""
import hashlib
import json
import wave
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CONFIG = json.loads((RAIZ / "config.json").read_text(encoding="utf8"))
PERFIL = CONFIG["default_profile"]
CARPETA = RAIZ / CONFIG["profile_dir"]


def comprobar(ruta, esperado):
    with ruta.open("rb") as stream:
        huella = hashlib.file_digest(stream, "sha256").hexdigest()
    if huella != esperado:
        raise ValueError(f"{ruta.name} no corresponde a la voz oficial {PERFIL}.")


def cargar_perfil(perfil=CARPETA):
    """Valida los archivos antes de cargar el modelo, sin conexión ni dependencias."""
    ficha = perfil / "perfil.json"
    comprobar(ficha, CONFIG["profile_sha256"])
    p = json.loads(ficha.read_text(encoding="utf8"))
    if (p["id"] != PERFIL or p["version"] != CONFIG["version"]
            or p["approval"] != "approved_by_author"):
        raise ValueError("El perfil no es el aprobado para los ejercicios.")
    wav, prompt = perfil / p["reference_audio"], perfil / p["prompt_cache"]
    comprobar(wav, p["reference_sha256"])
    comprobar(prompt, p["prompt_cache_sha256"])
    with wave.open(str(wav), "rb") as ref:
        if (ref.getnchannels(), ref.getsampwidth(), ref.getframerate()) != (1, 2, p["reference_sample_rate"]):
            raise ValueError("Se espera la referencia mono en PCM de 16 bits.")
    with prompt.open("rb") as f:
        cabecera = json.loads(f.read(int.from_bytes(f.read(8), "little")))
    meta = cabecera["__metadata__"]
    if (meta["texto"], meta["sha256"]) != (p["reference_text"], p["reference_sha256"]):
        raise ValueError("La referencia y los parámetros acústicos no coinciden.")
    return p


def comprobar_modelo(modelo, perfil):
    """Valida los pesos y los archivos de inferencia de la revisión de Qwen Base."""
    for nombre, esperado in perfil["base_model"]["files_sha256"].items():
        comprobar(modelo / nombre, esperado)


def prompt_torch(p):
    from qwen_tts.inference.qwen3_tts_model import VoiceClonePromptItem
    from safetensors.torch import load_file

    t = load_file(str(CARPETA / p["prompt_cache"]))
    return VoiceClonePromptItem(
        ref_code=t["0_ref_code"], ref_spk_embedding=t["0_ref_spk_embedding"],
        x_vector_only_mode=p["x_vector_only_mode"], icl_mode=p["icl_mode"],
        ref_text=p["reference_text"],
    )


# Interfaz para el guion de producción voz_ma.py de los ejercicios 10 y 11.
MODELO = "qwen-talker-1.7b-base-Q4_K_M.gguf"
CODEC = "qwen-tokenizer-12hz-Q8_0.gguf"


def QwenTTS(*args, **kwargs):
    from qwentts_cpp import QwenTTS as MotorGGUF

    return MotorGGUF(*args, **kwargs)


def referencia(perfil=CARPETA):
    """Adapta los mismos tensores para el motor cuantizado de los lotes anteriores."""
    import numpy as np

    p = cargar_perfil(perfil)
    contenido = (perfil / p["prompt_cache"]).read_bytes()
    n = int.from_bytes(contenido[:8], "little")
    h = json.loads(contenido[8:8 + n])
    datos = contenido[8 + n:]

    def tensor(nombre, tipo):
        descr = h[nombre]
        a, b = descr["data_offsets"]
        return np.frombuffer(datos[a:b], tipo).reshape(descr["shape"])

    return dict(ref_text=p["reference_text"],
                ref_codes=tensor("0_ref_code", "<i8").T.astype("int32"),
                ref_spk_emb=tensor("0_ref_spk_embedding", "<f4").copy())


def preparar(w, sr):
    """Respeta pausas internas y recorta solo los extremos."""
    import numpy as np

    if sr != 24000 or w.ndim != 1 or len(w) < 576 or not np.all(np.isfinite(w)):
        raise ValueError("Se requiere audio mono válido a 24 kHz.")
    pico = np.max(np.abs(w))
    nt = len(w) // 120
    rms = np.sqrt((w[:nt * 120].reshape(-1, 120) ** 2).mean(1))
    i = np.flatnonzero(rms > max(.00115, pico * .0034))
    if not i.size:
        raise ValueError("La toma no contiene voz detectable.")
    inicio = max(0, i[0] * 120 - round(.091 * sr))
    fin = min(len(w), i[-1] * 120 + round(.15 * sr))
    y = w[inicio:fin].copy()
    n = round(.012 * sr)
    rampa = np.linspace(0, 1, n)
    y[:n] *= rampa
    y[-n:] *= rampa[::-1]
    y *= min(.875 / np.max(np.abs(y)), .093 / np.sqrt(np.mean(y ** 2)))
    return y
