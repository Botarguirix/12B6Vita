"""Icono y LiveArea PERSONALES con el arte de tu copia del juego. NO se suben al repo ni se comparten.
Uso (desde la carpeta del proyecto):  python tools/livearea_personal.py <carpeta 12ibt6Low> [captura_menu.png]
  - icono (burbuja): el del ejecutable 12ibt6.exe, sobre papel claro
  - pic0 y botón Iniciar: splash.png del juego (bandido y logo)
  - fondo de la LiveArea: una captura del menú hecha con el motor en PC (por defecto work/m1.png)
Salida: motor/vita/sce_sys_personal/ (ignorada por git). CMake la usa si existe.
"""
import os, sys
from PIL import Image, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
juego = sys.argv[1]; menu = sys.argv[2] if len(sys.argv) > 2 else 'work/m1.png'
OUT = 'motor/vita/sce_sys_personal/'; PAPEL = (250, 249, 246); TINTA = (53, 43, 95)
os.makedirs(OUT + 'livearea/contents', exist_ok=True)

def icono_exe(exe):   # recurso de icono mas grande del .exe (formato PE leido a mano)
    from extract_exe_icon import biggest_icon
    return biggest_icon(exe)

def guarda(im, tam, nombre):   # la Vita pide PNG de 8 bits con paleta de 768 y sin transparencia (si no, error 0x8010113D)
    im = im.convert('RGB'); im = im if im.size == tam else im.resize(tam, Image.LANCZOS)
    q = im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG); p = q.getpalette()[:768]; q.putpalette(p + [0] * (768 - len(p)))
    q.save(OUT + nombre, optimize=True); print(nombre, tam, os.path.getsize(OUT + nombre) >> 10, 'KB')

def sobre_papel(im, tam, escala, dy=0, papel=None, dx=0):   # arte en tinta sobre blanco: se multiplica sobre el papel (el blanco desaparece)
    fondo = (papel or Image.new('RGB', tam, PAPEL)).copy(); k = escala * min(tam[0] / im.width, tam[1] / im.height)
    i = Image.new('RGB', im.size, (255, 255, 255)); i.paste(im, (0, 0), im if im.mode == 'RGBA' else None)
    i = i.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    x, y = (tam[0] - i.width) // 2 + dx, (tam[1] - i.height) // 2 + dy; zona = fondo.crop((x, y, x + i.width, y + i.height))
    fondo.paste(ImageChops.multiply(zona, i), (x, y)); return fondo

def tinta(im):   # caja de lo que no es blanco
    g = Image.new('RGB', im.size, (255, 255, 255)); g.paste(im, (0, 0), im if im.mode == 'RGBA' else None)
    return im.crop(ImageChops.invert(g.convert('L')).point(lambda v: 255 if v > 30 else 0).getbbox())

splash = tinta(Image.open(os.path.join(juego, 'splash.png')).convert('RGBA'))
logo = tinta(splash.crop((0, int(splash.height * 0.69), splash.width, int(splash.height * 0.835))))
ico = tinta(icono_exe(os.path.join(juego, '12ibt6.exe')).convert('RGBA'))
guarda(sobre_papel(ico, (128, 128), 0.86), (128, 128), 'icon0.png')
guarda(sobre_papel(splash, (960, 544), 0.94), (960, 544), 'pic0.png')
guarda(sobre_papel(logo, (280, 158), 0.88), (280, 158), 'livearea/contents/startup.png')
m = Image.open(menu).convert('RGB'); w, h = m.size; x0 = int(w * 0.36); cw = w - x0; ch = int(cw * 500 / 840)
fondo = m.crop((x0, h - 4 - ch, w, h - 4)).resize((840, 500), Image.LANCZOS)
fondo = sobre_papel(logo, (840, 500), 0.40, -175, fondo, -205)   # logo arriba, mezclado con el cielo
guarda(fondo, (840, 500), 'livearea/contents/bg.png')
