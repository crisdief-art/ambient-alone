# Uso, dentro de uma pasta com t1..t5.png: bash historia.sh ENTRADA.mp4 SAIDA.mp4 (frases de 14 a 44 s; mesmos parametros do loop.mp4, para o robo juntar sem recodificar)
P=""; for i in 1 2 3 4 5; do P="$P -loop 1 -framerate 24 -t 58 -i t$i.png"; done
F=""; prev=0:v; i=1
for se in "14 17.8 18.8" "20 22.8 23.8" "25 29 30" "31.2 36.2 37.2" "38.4 43 44"; do set -- $se "$@"
F="$F[$i]format=rgba,fade=in:st=$1:d=1:alpha=1,fade=out:st=$2:d=1:alpha=1[o$i];[$prev][o$i]overlay=enable='between(t,$1,$3)'[v$i];"; prev=v$i; i=$((i+1)); shift 3; done
ffmpeg -v error -y -i "$1" $P -filter_complex "${F}[v5]format=yuv420p[v]" -map "[v]" -frames:v 1388 -r 24 -c:v libx264 -preset medium -profile:v high -level 4.1 -b:v 8600k -maxrate 12000k -bufsize 24000k -g 48 -an -video_track_timescale 24000 "$2"
