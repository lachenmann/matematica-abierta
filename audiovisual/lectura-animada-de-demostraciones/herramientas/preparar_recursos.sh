#!/bin/sh
# sh preparar_recursos.sh RUTA/MA-Estilo-visual-Manim.zip
# Extrae apertura, música, emblema y tipografías del paquete de estilo y verifica sus huellas. No se versionan.
set -e
A=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); cd "$(dirname "$0")"; T=$(mktemp -d)
unzip -q "$A" -d "$T"; mkdir -p recursos
cp "$T"/audiovisual/ejercicios/recursos/* "$T"/audiovisual/ejercicios/desigualdades/04/media/clips/IntroMA.mp4 recursos/
cp -r "$T"/tipografias .
sha256sum -c recursos.sha256
