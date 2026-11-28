"""Agrupa las imágenes pag-*.png de un directorio en mosaicos de 3 columnas.
Uso: python mosaico.py <dir> <paginas_por_mosaico>"""
import sys, glob, os
from PIL import Image

d, k = sys.argv[1], int(sys.argv[2])
files = sorted(glob.glob(os.path.join(d, "pag-*.png")))
cols = 3
for n, start in enumerate(range(0, len(files), k), 1):
    ims = [Image.open(f) for f in files[start:start + k]]
    w = max(i.width for i in ims); h = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    m = Image.new("RGB", (cols * w, rows * h), "white")
    for j, im in enumerate(ims):
        m.paste(im, ((j % cols) * w, (j // cols) * h))
    m.save(os.path.join(d, f"mosaico-{n}.png"))
