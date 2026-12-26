#!/bin/bash
# outils/cote_a_cote.sh A B sortie.jpg colonnes t1 t2 … : images déjà rendues (build/preview) de deux épisodes, A à gauche, B à droite, à chaque instant
A=${1%/}/build/preview; B=${2%/}/build/preview; O=$3; C=$4; shift 4; T=$(mktemp -d); i=0
for t in "$@"; do f=$(printf t%06.2f.png $t); i=$((i+1)); ffmpeg -v error -y -i $A/$f -i $B/$f -filter_complex "[0]scale=432:-1[a];[1]scale=432:-1[b];[a][b]hstack,pad=iw+12:ih+12:6:6:white" $(printf $T/%03d.png $i) & done; wait
ffmpeg -v error -y -framerate 1 -i $T/%03d.png -vf "tile=${C}x$(( (i + C - 1) / C ))" -frames:v 1 -q:v 3 $O; echo $O
