"""Genera los íconos de instalación de Organizatones (por grado: turquesa; por colores: morado).
Diagrama de organizador en blanco dentro de la zona segura de los íconos «maskable» (80 % central).
Uso: python3 fuente/herramientas/iconos.py   (necesita Pillow)"""
from pathlib import Path
from PIL import Image, ImageDraw
REPO = Path(__file__).resolve().parents[2]

def icono(fondo, cajas, lado):
    k = 4; L = lado * k
    im = Image.new('RGB', (L, L), fondo); d = ImageDraw.Draw(im)
    u = L / 512
    d.rounded_rectangle([112*u, 112*u, 400*u, 400*u], radius=40*u, fill='white')
    arriba, abajo = (206*u, 146*u, 306*u, 206*u), [(136*u, 300*u, 212*u, 356*u), (218*u, 300*u, 294*u, 356*u), (300*u, 300*u, 376*u, 356*u)]
    cx = 256*u
    d.line([cx, 206*u, cx, 254*u], fill='#263238', width=int(8*u))
    d.line([174*u, 254*u, 338*u, 254*u], fill='#263238', width=int(8*u))
    for b in abajo:
        x = (b[0] + b[2]) / 2; d.line([x, 254*u, x, 300*u], fill='#263238', width=int(8*u))
    d.rounded_rectangle(arriba, radius=12*u, fill=cajas[0])
    for b, c in zip(abajo, cajas[1:]): d.rounded_rectangle(b, radius=12*u, fill=c)
    return im.resize((lado, lado), Image.LANCZOS)

for nombre, fondo, cajas in [('grado', '#0E8C91', ['#D84315', '#1565C0', '#2E7D32', '#6A1B9A']),
                             ('colores', '#6A1B9A', ['#D84315', '#1565C0', '#2E7D32', '#F9A825'])]:
    for lado in (192, 512):
        icono(fondo, cajas, lado).save(REPO / f'icono-{nombre}-{lado}.png', optimize=True)
        print(f'icono-{nombre}-{lado}.png')
