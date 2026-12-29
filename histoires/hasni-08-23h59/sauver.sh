#!/bin/bash
# bash sauver.sh DEBUT FIN : met les images calculées à l'abri dans rendu/images
cd "$(dirname "$0")"; o=rendu/images/f$(printf %05d $1)-$(printf %05d $2).mkv
nice ffmpeg -v error -y -framerate 24 -start_number $1 -i build/f/f%05d.png -frames:v $(($2-$1+1)) -c:v libx264 -preset fast -crf 8 -pix_fmt yuv444p -threads 2 $o; ls -la $o; ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $o
git add sauver.sh $o && git commit -qm "23H59 : sauvegarde des images $1 à $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01MadWdjJ7Z1fqcB89EEEDrh" && git push -q -u origin claude/happy-lovelace-m956dg; git status -sb | head -2
