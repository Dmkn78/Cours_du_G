#!/usr/bin/env python3
"""Planche de contrôle visuel : planche.py fichier.pdf sortie.png [dpi]"""
import subprocess, sys, tempfile, glob
from PIL import Image
pdf, out = sys.argv[1:3]; dpi = sys.argv[3] if len(sys.argv) > 3 else "80"
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["pdftoppm", "-r", dpi, "-png", pdf, t+"/p"], check=True)
    ims = [Image.open(f).convert("RGB") for f in sorted(glob.glob(t+"/p*.png"))]
w, h = ims[0].size; cols = min(3, len(ims)); rows = -(-len(ims)//cols)
M = Image.new("RGB", (w*cols, h*rows), "white")
for k, i in enumerate(ims): M.paste(i, ((k % cols)*w, (k//cols)*h))
M.save(out); print(out, M.size, len(ims), "pages")
