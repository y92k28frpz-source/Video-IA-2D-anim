#!/bin/bash
# outils/inserer.sh histoires/X [en parallèle, 1 par défaut] : rend la scène ajoutée (INS de montage.py = (image où elle entre, première image, dernière image)) par morceaux de 50 dans build/i. Reprend où il s'était arrêté.
cd "$(dirname "$0")/.."; export H=${1%/}; mkdir -p $H/build/i; read A B <<< $(python3 -c "import sys; sys.path.insert(0, '$H'); from montage import INS; print(INS[1], INS[2])")
un() { a=$1; b=$2; O=i/${a}_$b; [ -f $H/build/$O.mp4 ] && exit 0; L=$H/build/i/$a.log; DSF=1 Q="ss=2&ms=4" HQ=1 OUT=$O.tmp.mp4 node engine3d/render3d.js $H clip $(python3 -c "print($a / 30, $b / 30, sep=',')") > $L 2>&1
  n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $H/build/$O.tmp.mp4); if [ "$n" = $((b - a)) ] && ! grep -q pageerror $L; then mv $H/build/$O.tmp.mp4 $H/build/$O.mp4; rm $L; echo "$a-$b ok $(date +%T)"; else echo "$a-$b ECHEC ($n images) voir $L"; fi; }
export -f un; for ((a = A; a < B; a += 50)); do echo $a $((a + 50 < B ? a + 50 : B)); done | xargs -P ${2:-1} -L 1 bash -c 'un $0 $1'; echo "FINI $(ls $H/build/i/*_*.mp4 | grep -vc tmp) morceaux"
