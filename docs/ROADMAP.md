# 12 is Better Than 6 en PS Vita: estado y pasos

✅ visto en la Vita · 🖥️ solo en PC · ⬜ sin hacer.

## En la Vita (08-12-2026, PCH-1101, 444/222 MHz, versión nativa, mando programado y saltos de sala)
- ✅ Arranca en 8,5 s; logo, menú, selección de acto y tutorial se ven como en PC. Doce salas grandes corren sin cierres, en pruebas de unos 2 minutos.
- "Pasos" es la velocidad del juego (60 = normal). Las imágenes que se ven salen en el registro: `[imagenes]`.

| Sala (sin combate) | 1.ª prueba | Ahora, pasos | Lógica / dibujo |
|---|---|---|---|
| rm_tutor_new, tutor6, Laredo, San Antonio, mina china, indian_camp, huston_station, city | 60 (solo tutorial) | **60** | 2-5 / 4-7 ms |
| rm_19_manufactory | 18 | **60** | 6,8 / 7,3 ms |
| rm_59_endgame | - | **60** (mín. 57) | 6,5 / 7,2 ms |
| rm_hell_4 | - | **60** (mín. 57) | 7,5 / 6,8 ms |

Se ven 56-60 imágenes por segundo una vez cargada la sala. **Tiroteo** con autoapuntado, muriendo cada ~5 s (`rm_2`, `rm_19_manufactory`, `rm_hell_4`): 50-60 pasos y 30-50 imágenes. Esas medias incluyen los reinicios de sala (0,2-0,5 s).

Memoria: 70 MB de heap, 115 MB de texturas, VRAM libre 0,9 MB y 76 MB libres en la RAM de vitaGL.

## Atajos y recortes (permitidos por el usuario, 08-12). `save/sinatajos12` o `VS_SINATAJOS=1` los quita
- Plantas, suelos, paredes y rocas quietas no entran en el paso (sin efecto en el juego).
- Botellas, sillas, mesas, tejados, aves y moscas duermen a más de 500 px de la vista. Con trenes, balsa o diligencia, nadie duerme.
- Enemigos lejanos que no han visto al jugador: un paso sí y otro no.
- Huellas, vapor y escombros fuera de la vista se borran; como mucho 40 escombros.
- Como mucho 2 búsquedas de camino por paso en los eventos Step.
- Vita: sombras con un tercio de las capas (`gSombraPaso = 3`); se nota un leve escalonado.
- Puertas: sus pruebas de choque solo se hacen si giraron más de 5 grados (mismo resultado).
- Escombros en vuelo: sombra en C++ con capas juntadas, como las demás.
- Se salta una imagen solo si el retraso acumulado pasa de 9 ms.

Con los atajos apagados, huellas e imagen idénticas en 7 salas. Con ellos: tutorial hasta la segunda sala y las 130 salas base, sin cierres (🖥️).

## Copia usada
Steam 410110, build 3612466, carpeta `12ibt6Low`. `data.win`: 157 691 986 bytes, SHA-256 `a118f245e5fdbf1ba193f0f3588c07656564057b3abe509af2ad07ac8f6b2f1a`.

## Hecho (🖥️)
- Motor en `motor/`, copiado de SeaSaltVita. No falta ninguna de las 334 funciones; `effect_create_above` no dibuja nada todavía.
- **El juego va a 60 pasos por segundo, no a 90.** Las salas están marcadas a 90, pero `o_player` pone `room_speed = 60` al crearse (`global.FPS` vale 1). Logo, mapa y prólogos van a 30.
- Añadido: ratón y sus eventos, `instance_change`, gravedad, `score`, eventos de borde y de vista, sonido según la distancia, `font_add` y los recortes que la versión Low guarda reducidos.
- Logo, idioma, menú y selección de acto en español. Primera sala del tutorial completada con mando (diálogo, vagoneta, salida) y entrada en la segunda.
- Las 130 salas del juego base (desde `mine_1`) cargan y corren 100 pasos sin cerrarse. Eso no prueba que se puedan completar.
- El juego cierra las salas del DLC si no está comprado: el motor responde que no lo está.
- `scr_mb` y `o_box_Draw_0` (sombras) en C++: huellas e imagen idénticas en `rm_32_alamo` y `rm_19_manufactory`. Dibujo en PC: de 2,6 a 2,35 ms y de 2,9 a 2,4 ms.

Tiroteos (08-12, 🖥️, **sin ver aún en la Vita**): puertas, escombros y líneas de texto recordadas. Huellas e imagen iguales al programa anterior en 4 salas con tiroteo; con el límite de 40 escombros cambian las huellas en 2, como se esperaba. `work/compara2.sh` lo repite. Programa anterior en `build/vita_antes/` para medir antes y después.

## Texto y botones (08-12)
- Letra un 25 % mayor y globos un 40 % (`gTextoK`, `gfx::lupa`); 280 letras o más, a su tamaño. `save/textooriginal` lo quita.
- Con mando, `scr_translate` pone iconos de la Vita. SELECT lanza dinamita (además del panel trasero).
- `string_*` cuentan letras y no bytes, como GameMaker: base de huellas nueva (`tools/compara.sh`).
- 🖥️ Comprobado: tiroteo, enemigos que persiguen y rompen puertas, muerte y reinicio, guardar y "continuar", pausa, sonido grabado sin saturar.

## Qué falta
**Solo puede hacerlo el usuario**
- ⬜ Jugar el tutorial y varios niveles con las manos: comodidad de L (amartillar) y R (disparar), tamaño del texto, sonido en la consola, escalonado de las sombras y enemigos raros.

**Trabajo en el motor**
- ⬜ Tiroteos: pasar de 30-50 a 60 imágenes (dibujo 7-9 ms, de ellos 3,5-6 en eventos Draw).
- ⬜ VRAM: solo 0,9 MB libres. Soltar las texturas de los menús durante la partida.
- ⬜ Entrada a sala: tras morir, `rm_2` 205 → 154 ms y `rm_19_manufactory` 465 → 340 ms (rejilla de caminos recordada por caja, 08-12, 🖥️ idéntico y visto en la Vita). La primera entrada sigue en 0,4-0,5 s.
- ⬜ `effect_create_above`, único efecto que no se dibuja.

**Pruebas pendientes**
- ⬜ Actos 1 a 4 completos, tiendas, sombreros, arena, modo infierno, mapa, trenes, balsa y diligencia.
- ⬜ Sesión de 60 minutos o más para buscar fugas de memoria.
- ⬜ Consola sin CapUnlocker ni DMR.

**Acabado**
- 🖥️ Icono y LiveArea personales (13-12): `python tools/livearea_personal.py <carpeta Low>` los saca del arte de tu copia (icono del .exe, `splash.png` y una captura del menú) a `motor/vita/sce_sys_personal/`, que git ignora. Sin ver aún en la consola.
- 🖥️ Dibujo "LT / RT" de los diálogos: con mando sale el icono R de la Vita (13-12). Huellas iguales al commit anterior en 4 salas.
- ⬜ Logros con su nombre. Letras chinas.

## Notas técnicas
Ya aplicado, con resultado idéntico: recorte con la vista inclinada (era lo más caro), sombras y suelo en C++, respuesta recordada de las colisiones, saltos por distancia en máscaras giradas, vecinas de huellas, sin los ganchos de Valdis y pasos sin imagen más ligeros.

Versión nativa (personal, no compartir): `build/pc/vsaot work/out/vsdata/game.vsd build/aot_gen 6000` y compilar en `build/vita_aot` con `-DVS_AOT=ON`. Prueba en WSL: `EB=build/vita_aot EBOOT=1 bash tools/vita/prueba.sh t3 35 20 20 20`. Comparar siempre antes con `tools/compara.sh`: 7 salas, 525 huellas e imágenes idénticas al original (🖥️).

Medir por script en la Vita: `save/profphase` (deja el código nativo). `save/prof` **lo apaga** y mide el juego interpretado: no usarlo para decidir. Cualquiera de los dos frena mucho (15-20 imágenes): solo sirve para ordenar.

Tiroteo en `rm_2` con `profphase` (08-12, ms por imagen, inflados): `o_player_Draw_73` (marcador y diálogo) 1,8 · `o_enemy_Step` 1,8 · `o_player_Draw_0` 1,4 · `o_garbage_Draw` 1,3 · `o_enemy_Alarm_1` 1,1 · `o_enemy_gun_Step` 1,0 · `o_door_Step` 1,0. Ninguno domina.

## Controles (en la consola solo se han probado con mando programado)
Sticks: mover y apuntar · L amartillar · R disparar · ✕ acción · ○ cambiar arma · □ recargar (según los botones que define el juego) · panel trasero: izquierda autoapuntar, derecha dinamita · SELECT dinamita · START pausa · pantalla táctil = ratón.

## Repetir las pruebas
- Datos: `build/pc/vsconv all <data.win> <carpeta Low> work/out` y `build/pc/vsfont <carpeta Low>/NotoSerifCJKsc-Regular.otf <carpeta Low>/localization.csv work/out/vsdata/fuente.bin`.
- PC: `build/pc/vsrunner work/out/vsdata <carpeta Low> <partidas>`. Mando y ratón programados en `<partidas>/guion.txt`; recorrido de salas con `VS_TOUR=lista VS_TOURN=100`; `VS_SINNATIVO=1` usa los scripts originales.
- Un cambio de velocidad solo vale si coinciden las huellas (`--det 5 --hash 50`).
- VPK personal con datos (no compartir): `python tools/vpk_personal.py <carpeta Low>`.
