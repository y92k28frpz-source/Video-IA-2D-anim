#!/bin/bash
# bash rendre.sh PYTHON_BLENDER [secondes] : images finales 720×1280 dans build/f/, reprend où il s'était arrêté
cd "$(dirname "$0")" && mkdir -p build/f && rm -f build/f/*.tmp.png; timeout ${2:-7000} "$1" film.py build/f 720 7 0-2080 >> build/rendu.log 2>&1; ls build/f | grep -vc tmp
