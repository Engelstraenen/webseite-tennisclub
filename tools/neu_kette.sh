#!/bin/zsh
# Neue native Dreamina-Clips: 720p -> 4K (Real-ESRGAN x2plus, 24 fps) -> Web (all-intra Scroll-Datei) + Poster
# Aufruf: tools/neu_kette.sh <name> <quelle-720p.mp4> <hoch|quer> [dauer_s]
#   hoch: 720x1280 -> 2160x3840 Master -> site/assets/video/<name>-m.mp4 (1080x1920)
#   quer: 1280x720 -> 3840x2160 Master -> site/assets/video/<name>.mp4 (2560x1440)
set -e
cd "${0:A:h}/.."
N=$1; SRC=$2; ART=$3; DAUER=${4:-}
UP=~/Library/Caches/video-upscale
mkdir -p medien/4k medien/neu
if [[ $ART == hoch ]]; then BR=2160; OUT=site/assets/video/$N-m.mp4; SC=1080:1920; MAX=${MAXB:-10500000}; POST=site/assets/img/$N-poster-m.webp
else BR=3840; OUT=site/assets/video/$N.mp4; SC=2560:1440; MAX=20000000; POST=site/assets/img/$N-poster.webp; fi
M=medien/4k/$N-neu-4k.mp4
FPS=$(ffprobe -v error -select_streams v -show_entries stream=avg_frame_rate -of csv=p=0 "$SRC")
echo "fps $FPS"
# nur ein Upscale gleichzeitig auf der GPU
while pgrep -f "python[^ ]* [^ ]*upscale_vid[.]py --gewichte" >/dev/null; do sleep 30; done
[[ -f $M ]] || $UP/venv/bin/python $UP/upscale_vid.py --gewichte $UP/RealESRGAN_x2plus.pth --in "$SRC" --out "$M" --breite $BR --fps 24
T=(); [[ -n $DAUER ]] && T=(-t $DAUER)
[[ -f $OUT ]] && cp "$OUT" "medien/video/$(basename $OUT .mp4)-alt-v16.mp4" 2>/dev/null || true
for CRF in ${=CRFS:-24 26 28 30}; do
  ffmpeg -v error -y -i "$M" $T -vf "fps=24,scale=${SC}:flags=lanczos,unsharp=5:5:0.5" -an -c:v libx264 -preset slow -crf $CRF -g 1 -pix_fmt yuv420p -movflags +faststart /tmp/tk_$N.mp4
  S=$(stat -f %z /tmp/tk_$N.mp4); echo "crf $CRF -> $S"
  (( S <= MAX )) && break
done
cp /tmp/tk_$N.mp4 "$OUT"; rm /tmp/tk_$N.mp4
ffmpeg -v error -y -i "$OUT" -frames:v 1 /tmp/tk_post.png && python3 -c "from PIL import Image; Image.open('/tmp/tk_post.png').save('$POST',quality=82)"
ls -la "$OUT" "$POST"
