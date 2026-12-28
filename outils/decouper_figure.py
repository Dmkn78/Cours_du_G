#!/usr/bin/env python3
"""Découpe une figure dans une page de PDF.
Usage : decouper_figure.py source.pdf page x0 y0 x1 y1 sortie.png [dpi]
x0,y0,x1,y1 : fractions de la page (0 à 1), origine en haut à gauche."""
import subprocess, sys, tempfile, pathlib
from PIL import Image
pdf, page = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(float, sys.argv[3:7])
out = pathlib.Path(sys.argv[7]); dpi = sys.argv[8] if len(sys.argv) > 8 else "200"
out.parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["pdftoppm", "-r", dpi, "-f", page, "-l", page, "-png", "-singlefile", pdf, t + "/p"],
                   check=True, stderr=subprocess.DEVNULL)
    im = Image.open(t + "/p.png"); w, h = im.size
    im.crop((int(x0*w), int(y0*h), int(x1*w), int(y1*h))).save(out)
print(out, Image.open(out).size)
