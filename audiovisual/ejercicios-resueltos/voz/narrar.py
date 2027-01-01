"""Narra una toma aprobada con la voz oficial de los ejercicios de Matemática Abierta."""
import argparse
import hashlib
import json
import os
from pathlib import Path

from proveedor_qwen import CARPETA, CONFIG, RAIZ, cargar_perfil, comprobar, comprobar_modelo, prompt_torch

MODELO_LOCAL = RAIZ.parents[1] / "voz/experimentos/MA_VOICE_003/models/base17"


def cargar_motor(modelo, perfil):
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    import torch
    from qwen_tts import Qwen3TTSModel

    torch.set_num_threads(perfil["threads"])
    torch.set_num_interop_threads(perfil["interop_threads"])
    return Qwen3TTSModel.from_pretrained(
        str(modelo.resolve()), device_map="cpu", dtype=getattr(torch, perfil["dtype"]),
        attn_implementation=perfil["attention"], local_files_only=True,
    )


def narrar(motor, perfil, prompt, texto, salida):
    import numpy as np
    import soundfile as sf
    import torch

    torch.manual_seed(perfil["seed"])
    ondas, hz = motor.generate_voice_clone(
        text=[texto], language=perfil["language"], voice_clone_prompt=[prompt],
        max_new_tokens=perfil["max_new_tokens_per_cue"], **perfil["sampling"],
    )
    y = ondas[0]
    if hz != 24000 or y.ndim != 1 or not y.size or not np.isfinite(y).all() or np.max(np.abs(y)) < .01:
        raise ValueError("La toma no contiene audio válido a 24 kHz.")
    if len(y) >= 18 * hz:
        raise ValueError("La toma llega a 18 segundos. Divídela en una pausa natural.")
    if np.max(np.abs(y)) >= 1:
        y = y * (.95 / np.max(np.abs(y)))
    salida.parent.mkdir(parents=True, exist_ok=True)
    info = {
        "perfil": perfil["id"], "version": perfil["version"], "voz": perfil["voice_id"],
        "perfil_sha256": CONFIG["profile_sha256"], "modelo": perfil["base_model"]["repo"],
        "revision": perfil["base_model"]["revision"],
        "referencia_sha256": perfil["reference_sha256"], "prompt_sha256": perfil["prompt_cache_sha256"],
        "texto": texto, "semilla": perfil["seed"], "hz": hz, "segundos": len(y) / hz,
    }
    sf.write(salida, y, hz, subtype="PCM_16")
    info["sha256"] = hashlib.sha256(salida.read_bytes()).hexdigest()
    salida.with_suffix(".json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    print(f"{salida} · {info['segundos']:.2f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--verificar", action="store_true", help="Comprueba la voz sin sintetizar audio.")
    grupo.add_argument("--texto", help="Texto hablado de una toma del guion.")
    parser.add_argument("--salida", type=Path, help="Nombre de un WAV nuevo.")
    parser.add_argument("--modelo", type=Path, help="Carpeta local de Qwen Base. Con --verificar coteja también los pesos.")
    args = parser.parse_args()
    p = cargar_perfil()
    print(f"Voz oficial verificada · {p['id']} v{p['version']} · {p['reference_sha256']}", flush=True)
    if args.verificar:
        comprobar(CARPETA / p["approved_narration"], p["approved_narration_sha256"])
        if args.modelo:
            comprobar_modelo(args.modelo, p)
            print(f"Modelo verificado · {p['base_model']['repo']} · {p['base_model']['revision']}")
        return
    if not args.texto.strip() or not args.salida or args.salida.suffix.lower() != ".wav":
        parser.error("Se necesitan el texto y una salida .wav.")
    if args.salida.exists() or args.salida.with_suffix(".json").exists():
        parser.error("Ya existe la toma o su ficha. Elige un nombre nuevo.")
    modelo = args.modelo or MODELO_LOCAL
    if not modelo.is_dir():
        parser.error(f"Indica la carpeta local de {p['base_model']['repo']} con --modelo.")
    comprobar_modelo(modelo, p)
    motor = cargar_motor(modelo, p)
    narrar(motor, p, prompt_torch(p), args.texto.strip(), args.salida)


if __name__ == "__main__":
    main()
