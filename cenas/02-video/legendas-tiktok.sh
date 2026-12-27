E="-c:v libx264 -preset medium -profile:v high -level 4.2 -pix_fmt yuv420p -r 24 -g 48 -an -video_track_timescale 24000 -b:v 3900k -maxrate 5200k -bufsize 10400k"
T="[1]format=rgba,fade=out:st=5.0:d=0.6:alpha=1[a];[2]format=rgba,fade=in:st=6.2:d=0.6:alpha=1,fade=out:st=9.8:d=0.6:alpha=1[b];[3]format=rgba,fade=in:st=10.8:d=0.6:alpha=1,fade=out:st=17.4:d=0.6:alpha=1[c];[4]format=rgba,fade=in:st=25:d=0.8:alpha=1,fade=out:st=34.2:d=0.8:alpha=1[d];[5]format=rgba,fade=in:st=51.2:d=0.6:alpha=1,fade=out:st=56.8:d=0.8:alpha=1[e];[0][a]overlay=enable='lt(t,5.7)'[1a];[1a][b]overlay=enable='between(t,6.1,10.5)'[1b];[1b][c]overlay=enable='between(t,10.7,18.1)'[1c];[1c][d]overlay=enable='between(t,24.9,35.1)'[1d];[1d][e]overlay=enable='between(t,51.1,57.7)',format=yuv420p"
P=""; for i in 1 2 3 4 5; do P="$P -loop 1 -framerate 24 -i x$i.png"; done
ffmpeg -v error -y -i ../pe.mp4 $E -pass 1 -passlogfile pl -f null /dev/null
ffmpeg -v error -y -i ../pe.mp4 $E -pass 2 -passlogfile pl tiktok-loop.mp4
ffmpeg -v error -y -i ../pe.mp4 $P -filter_complex "$T" -frames:v 1388 $E tiktok-intro.mp4
echo ok > f2
