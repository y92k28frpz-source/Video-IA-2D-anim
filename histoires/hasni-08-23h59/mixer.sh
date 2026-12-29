#!/bin/bash
# bash mixer.sh [gain] : son.py → build/son.m4a (avec musique) et build/son-sans-musique.m4a
cd "$(dirname "$0")" && mkdir -p build && set -e
for m in 1 0; do [ $m = 1 ] && o=son || o=son-sans-musique; (MUSIQUE=$m python3 son.py build/$o.mix.wav; ffmpeg -v error -y -i build/$o.mix.wav -af "acompressor=threshold=-24dB:ratio=2.2:attack=12:release=220:makeup=2,volume=${1:-2}dB,aresample=176400,alimiter=limit=0.80:attack=2:release=80:level=false,aresample=44100" -c:a aac -b:a 256k build/$o.m4a; echo $o; ffmpeg -hide_banner -i build/$o.m4a -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:|LRA:") & done; wait
