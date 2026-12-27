#!/bin/bash
# bash couper.sh sortie.mp4 : colle les morceaux de build/u sans les images A à B-1 (voir montage.py), avec son et sous-titres
cd "$(dirname "$0")"; ls build/u/*_*.mp4 | grep -v tmp | sort -t/ -k3 -V | sed "s|.*|file '$PWD/&'|" > build/liste.txt; read A Z <<< $(python3 -c "from montage import A, B; print(A, B - 1)")
ffmpeg -v error -y -r 30 -f concat -safe 0 -i build/liste.txt -i build/son.m4a -vf "select='not(between(n,$A,$Z))',setpts=N/30/TB,ass=build/st.ass:fontsdir=police" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 11000k -bufsize 16000k -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart "$1"
