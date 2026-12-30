# python3 profil.py : carré 1080 pour TikTok depuis build/preview/t090.50.png + aperçu rond (grand et petit)
import subprocess,os
D=os.path.dirname(os.path.abspath(__file__))+'/'; I=D+'build/preview/t090.50.png'
subprocess.run(['ffmpeg','-v','error','-y','-i',I,'-vf','crop=1800:1800:180:735,scale=1080:1080:flags=lanczos,eq=saturation=1.12:contrast=1.06,eq=gamma=.92','-frames:v','1',D+'photo-de-profil.png'],check=True)
r="format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*lte(hypot(X-W/2,Y-H/2),W/2)'"
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'photo-de-profil.png','-f','lavfi','-i','color=white:s=1000x700','-filter_complex',f'[0]split=3[c][a][b];[a]scale=600:600,{r}[A];[b]scale=120:120,{r}[B];[c]nullsink;[1][A]overlay=40:50[x];[x][B]overlay=740:290','-frames:v','1',D+'build/apercu.png'],check=True)
