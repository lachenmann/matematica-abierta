#!/bin/sh
# Ubuntu/Debian. Deja los modelos de voz en ${VOCES:-$HOME/voces}. En macOS: brew install ffmpeg cairo pango pkg-config + MacTeX.
set -e
apt-get update -qq; apt-get install -y -qq libpango1.0-dev libcairo2-dev pkg-config dvisvgm
pip install --break-system-packages -q manim kokoro-onnx soundfile sherpa-onnx
V=${VOCES:-$HOME/voces}; mkdir -p "$V"; cd "$V"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || curl -fL -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done
[ -d sherpa-onnx-whisper-small ] || curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj
