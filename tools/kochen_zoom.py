#!/usr/bin/env python3
"""Küchenfilm: sanfter Zoom auf Teller + linke Hand, solange die rechte Hand den Löffel holt (Griff bleibt außerhalb des Bildes).
python3 tools/kochen_zoom.py <in.mp4> <out.mp4> [crf]"""
import subprocess, sys, json, numpy as np, cv2
src, dst = sys.argv[1], sys.argv[2]; crf = sys.argv[3] if len(sys.argv) > 3 else '14'
pr = json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','json',src],capture_output=True,text=True).stdout)['streams'][0]
W, H = pr['width'], pr['height']
# (Zeit, Zoom, Mitte x, Mitte y) – dazwischen weich (smoothstep)
K = [(0, 2.0, .47, .74), (15.1, 2.4, .47, .78), (99, 2.4, .47, .78)]
def at(t):
    for (a, za, xa, ya), (b, zb, xb, yb) in zip(K, K[1:]):
        if a <= t <= b:
            u = (t - a) / (b - a)
            return za + (zb - za) * u, xa + (xb - xa) * u, ya + (yb - ya) * u
    return 1, .5, .5
rd = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-vf','fps=24','-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-an','-c:v','libx264','-preset','slow','-crf',crf,'-pix_fmt','yuv420p','-movflags','+faststart',dst], stdin=subprocess.PIPE)
n = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    z, cx, cy = at(n / 24)
    w, h = W / z, H / z
    x0 = min(max(cx * W - w / 2, 0), W - w); y0 = min(max(cy * H - h / 2, 0), H - h)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    wr.stdin.write(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4).tobytes()); n += 1
wr.stdin.close(); wr.wait(); print('Bilder', n)
