#!/bin/sh
# Desde la carpeta del video: [Q=1] sh hacer.sh SALIDA.mp4 E1 E2 ...
# Dibuja las escenas que falten en fin/ y monta: apertura oficial (una vez, música a -18 dB) + escenas + locución intacta desplazada 7 s
set -e
export KIT_SCRIPTS="$(cd "$(dirname "$0")" && pwd)"; R="$KIT_SCRIPTS/recursos"; O=$1; shift; D=1080p24; F=fin; W=1920:1080; [ -n "$Q" ] && D=360p24 && F=ensayo && W=640:360
mkdir -p $F ~/.fonts; cp -r "$KIT_SCRIPTS/tipografias" .; cp "$KIT_SCRIPTS"/tipografias/*/*.ttf ~/.fonts/; fc-cache -f; : > $F/lista.txt
for e in "$@"; do
  [ -s $F/$e.mp4 ] || { manim -v ERROR --disable_caching --progress_bar none --media_dir m_$e escenas.py $e && cp m_$e/videos/escenas/$D/$e.mp4 $F/$e.t.mp4 && mv $F/$e.t.mp4 $F/$e.mp4; } || { echo "Falló $e"; exit 1; }
  echo "file '$e.mp4'" >> $F/lista.txt
done
[ -s narracion.wav ] || ffmpeg -y -loglevel error -i narracion_cruda.wav -af "highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=4000:t=q:w=1.2:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160,loudnorm=I=-16:TP=-1.5:LRA=8,aresample=48000" -ac 2 narracion.wav
python3 "$KIT_SCRIPTS/subtitulos.py" 7 > /dev/null
T=$(for e in "$@"; do ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $F/$e.mp4; done | awk '{n+=$1} END {printf "%.6f",(n+168)/24}')
ffmpeg -y -loglevel error -stats_period 60 -i "$R/IntroMA.mp4" -f concat -i $F/lista.txt -i "$R/intro-musica.wav" -i narracion.wav -i subtitulos.srt \
 -filter_complex "[0:v]scale=$W,setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1[v];[2:a]volume=-18dB[m];[3:a]apad=pad_dur=6[n];[m][n]concat=n=2:v=0:a=1[s]" \
 -map "[v]" -map "[s]" -map 4:s -r 24 -c:v libx264 -preset medium -crf 17 -profile:v high -c:a aac -b:a 192k -ar 48000 -ac 2 -c:s mov_text -disposition:s:0 0 -metadata:s:a:0 language=spa -metadata:s:s:0 language=spa \
 -metadata title="${TITULO:-$O}" -metadata comment="Lectura animada de demostraciones, Matemática Abierta. Música de apertura: Simple Piano Logo, de _MC5_, https://freesound.org/people/_MC5_/sounds/524847/, CC BY 4.0; adaptación de siete segundos con fundido final y ajuste de volumen. Voz sintética: ${VOZ:-Kokoro v1.0, em_alex}." -t $T -movflags +faststart "$O"
