"""Proveedor opcional de lecturas base con el perfil sintético de los ejercicios."""
import hashlib
import json

import numpy as np
import soundfile as sf
from qwentts_cpp import QwenTTS

PERFIL = "MA-VOICE-v1.0"
HUELLA = "5c4483ad677cbcc8c564e55a536134864ff5123e0f254f75ed3d2295545bb35b"
MODELO = "qwen-talker-1.7b-base-Q4_K_M.gguf"
CODEC = "qwen-tokenizer-12hz-Q8_0.gguf"


def referencia(perfil):
    meta = json.loads((perfil / "perfil.json").read_text(encoding="utf-8-sig"))
    contenido = (perfil / "voice_clone_prompt.safetensors").read_bytes()
    if meta["id"] != PERFIL or hashlib.sha256(contenido).hexdigest() != HUELLA:
        raise ValueError(f"El perfil no corresponde a {PERFIL}.")
    n = int.from_bytes(contenido[:8], "little")
    h = json.loads(contenido[8:8 + n])
    datos = contenido[8 + n:]

    def tensor(nombre, tipo):
        descr = h[nombre]
        a, b = descr["data_offsets"]
        return np.frombuffer(datos[a:b], tipo).reshape(descr["shape"])

    return dict(ref_text=meta["reference_text"],
                ref_codes=tensor("0_ref_code", "<i8").T.copy().astype("int32"),
                ref_spk_emb=tensor("0_ref_spk_embedding", "<f4").copy())


def preparar(w, sr):
    """Respeta pausas internas y recorta solo los extremos."""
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


def sintetizar(tomas, destino, perfil, modelos, ajustes):
    """Recibe el texto de las tomas seleccionadas. Solo escribe en el lote temporal."""
    voz = referencia(perfil)
    variantes = {k: grupo for grupo in ajustes.get("variantes", []) for k in grupo["tomas"]}
    limite = ajustes.get("max_new_tokens", 184)
    with QwenTTS(modelos / MODELO, modelos / CODEC,
                 codec_chunk_sec=12, log_level="warning") as motor:
        for clave, texto in tomas.items():
            cfg = variantes.get(clave, ajustes)
            x, sr = motor.synthesize(text=texto, lang="spanish",
                                     seed=cfg.get("semilla", 20261023),
                                     temperature=cfg.get("temperatura", .90),
                                     max_new_tokens=limite, **voz)
            if len(x) >= limite * 1920:
                raise ValueError(f"{clave} alcanzó el límite. Divide la frase y revisa el guion.")
            sf.write(destino / f"{clave}.wav", preparar(x, sr), sr, subtype="PCM_16")
