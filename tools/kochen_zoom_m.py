#!/usr/bin/env python3
"""Handy 9:16 vom 4K-Küchenfilm: eng auf dem Teller, langsamer Zoom (wie Desktop). python3 tools/kochen_zoom_m.py <4k.mp4> <out.mp4>"""
import subprocess, sys, numpy as np, cv2
src, dst = sys.argv[1], sys.argv[2]; W, H, OW, OH = 3840, 2160, 1080, 1920
rd = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{OW}x{OH}','-r','24','-i','-','-an','-vf','unsharp=5:5:0.4','-c:v','libx264','-g','1','-crf','30','-pix_fmt','yuv420p','-movflags','+faststart',dst], stdin=subprocess.PIPE)
n = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3); u = min(1, n / 360)
    h = 1900 - 400 * u; w = h * 9 / 16; cx, cy = .47 * W, (.70 + .06 * u) * H
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h); z = OW / w
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    wr.stdin.write(cv2.warpAffine(f, M, (OW, OH), flags=cv2.INTER_LANCZOS4).tobytes()); n += 1
wr.stdin.close(); wr.wait(); print('Bilder', n)
