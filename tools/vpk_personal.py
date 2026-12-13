"""VPK personal para la consola propia: el de build/vita mas los datos del juego. NO COMPARTIR.
Uso (desde la carpeta del proyecto): vpk_personal.py <carpeta 12ibt6Low> [salida]"""
import glob, os, shutil, sys, zipfile
juego = sys.argv[1]; sal = sys.argv[2] if len(sys.argv) > 2 else 'build/personal/12b6_personal.vpk'
os.makedirs(os.path.dirname(sal), exist_ok=True); base = 'build/vita_aot/vsvita.vpk' if os.path.exists('build/vita_aot/vsvita.vpk') else 'build/vita/vsvita.vpk'; shutil.copyfile(base, sal); print('base', base); n = t = 0
with zipfile.ZipFile(sal, 'a', zipfile.ZIP_STORED) as z:
    def mete(f, a):
        global n, t
        z.write(f, a); n += 1; t += os.path.getsize(f)
    for d, _, fs in os.walk('work/out/vsdata'):
        for f in fs: mete(os.path.join(d, f), 'vsdata/' + os.path.relpath(os.path.join(d, f), 'work/out/vsdata').replace(os.sep, '/'))
    for f in glob.glob(glob.escape(juego) + '/*.ogg') + [juego + '/localization.csv']: mete(f, 'game/' + os.path.basename(f))
print(sal, n, 'ficheros', t >> 20, 'MB')
