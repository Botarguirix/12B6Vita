# 12 is Better Than 6 para PS Vita

Port no oficial y sin ánimo de lucro de **12 is Better Than 6** para PS Vita. Es un motor propio que lee los archivos de **tu copia original** del juego y los ejecuta en la consola.

> **Aquí no está el juego.** Este repositorio no incluye gráficos, música, sonidos, textos ni niveles. Sin una copia original comprada, no sirve para jugar.

## Estado

En desarrollo. En la consola arranca, se ve completo y se puede pelear. **Todavía no se ha jugado entero.**

| Dónde | Velocidad en la consola (60 = normal) |
|---|---|
| Tutorial y 10 salas grandes, sin combate | 60 |
| Tiroteo en salas grandes | 50-60, con 30-50 imágenes por segundo |

Medido a 444 MHz en una PCH-1101 con los plugins CapUnlocker y DMR, con mando programado. Sin los plugins no se ha probado.

**Recortes:** sombras con menos capas, menos huellas y escombros, y los objetos y enemigos lejanos que no te han visto trabajan menos. Para quitarlos, crea un archivo vacío llamado `sinatajos12` en `ux0:data/12b6/save`.

Detalles y pendientes: [docs/ROADMAP.md](docs/ROADMAP.md).

## Hace falta tu copia original

Compra el juego: [12 is Better Than 6 en Steam](https://store.steampowered.com/app/410110/). Se usa la carpeta `12ibt6Low` de la build 3612466. El DLC no está soportado.

## No a la piratería

- No uses este port con copias descargadas o prestadas. No se da ayuda con ellas.
- No pidas ni compartas los archivos del juego, ni los originales ni los convertidos.
- **No compartas ningún VPK ya compilado:** lleva los datos del juego o su lógica traducida. Tampoco las carpetas `work/` y `build/`.
- No lo vendas ni cobres por instalarlo.

## Hecho con vibecoding

Una persona decide qué se hace y marca el rumbo; el código lo escribe una inteligencia artificial (Claude, de Anthropic). Nadie lo ha revisado línea a línea: puede tener fallos. Úsalo bajo tu responsabilidad y guarda copia de lo que te importe.

## Controles

| Botón | Acción |
|---|---|
| Sticks | Mover y apuntar |
| L, luego R | Amartillar y disparar |
| ✕ | Acción y cerrar diálogos |
| ○ / □ | Cambiar arma / recargar |
| SELECT o panel trasero derecho | Dinamita |
| Panel trasero izquierdo | Autoapuntar |
| START | Pausa |
| Pantalla táctil | Como un ratón |

## Cómo se prepara

Hace falta una PS Vita con homebrew y `libshacccg.suprx` en `ur0:data` y, en Windows, [VitaSDK](https://vitasdk.org) con vitaGL, MSYS2 (UCRT64) con CMake, Ninja, SDL2, zlib y libvorbis, y Python 3. Cambia `<Low>` por la ruta de `12ibt6Low`.

```
cmake -S motor -B build/pc -G Ninja
cmake --build build/pc
build/pc/vsconv all "<Low>/data.win" "<Low>" work/out
build/pc/vsfont "<Low>/NotoSerifCJKsc-Regular.otf" "<Low>/localization.csv" work/out/vsdata/fuente.bin
build/pc/vsaot work/out/vsdata/game.vsd build/aot_gen 6000
python tools/livearea_personal.py "<Low>"
cmake -S motor -B build/vita -G Ninja -DVS_AOT=ON -DCMAKE_TOOLCHAIN_FILE=<vitasdk>/share/vita.toolchain.cmake
cmake --build build/vita
python tools/vpk_personal.py "<Low>"
```

El VPK queda en `build/personal`. **Es solo para ti.**

## Derechos

- **12 is Better Than 6** y todo su contenido son de sus dueños. Este proyecto no está afiliado a ellos ni a Sony, ni cuenta con su respaldo.
- `motor/third_party` contiene `stb_image` y `stb_truetype`, de Sean Barrett.

Si representas a los dueños del juego y quieres cambiar o retirar algo, abre un *issue*.
