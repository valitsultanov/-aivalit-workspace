#!/usr/bin/env python3
"""Contact sheet of images/videos: python3 sheet.py out.jpg file1 file2 ... (videos: middle frame)."""
import subprocess, sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
ims = []
for f in files:
    if f.endswith('.mp4'):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '2', '-i', f, '-frames:v', '1', '/tmp/_sheet.png'], check=True)
        f = '/tmp/_sheet.png'
    im = Image.open(f).convert('RGB'); im.thumbnail((450, 800)); ims.append(im)
h = max(i.height for i in ims)
c = Image.new('RGB', (sum(i.width for i in ims), h), 'black'); x = 0
for i in ims: c.paste(i, (x, 0)); x += i.width
c.save(out, quality=85)
