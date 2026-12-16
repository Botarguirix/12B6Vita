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
Reglas y método: `_VitaComun/conocimiento` (01 arranque, 05 rendimiento, 06 pruebas, 08 publicar, 10 mejoras). Clasificación de rendimiento: ✅ ≥ 58 imágenes · 🟡 30-58 (solo salas exigentes, con la lógica a 60 pasos) · ❌ < 30. Cuellos de botella se etiquetan `[CPU-bound]`, `[GPU-bound]`, `[VMEM-bound]`, `[RAM-bound]`.

**Hoy:** tiroteos ✅ a 60 la mayor parte de los segundos (mediana 59-60, .48), con caídas al reiniciar la sala tras morir (0,3-0,5 s) 🟡 `[CPU-bound]`; media 47-49 imágenes en la prueba que muere cada 5 s. Resto de salas medidas ✅.

**1. Solo puede hacerlo el usuario**
- ⬜ Jugar el tutorial y varios niveles con las manos: comodidad de L (amartillar) y R (disparar), tamaño del texto, sonido, escalonado de las sombras y enemigos raros. Reportar en lista numerada (qué pasó, dónde); cada punto se cierra con evidencia.
- ⬜ Revisar la traducción (español latino: sin «coger», «vale» ni «tío»), en un Excel por secciones.
- ⬜ Ver en la consola el icono y la LiveArea personales (13-12) y el icono R de los diálogos.
- ⬜ Consola sin CapUnlocker ni DMR (la memoria debe quedar bajo 381 MiB de RAM y 112 MiB de VRAM).
- ⬜ Subir relojes con PSVshell solo si lo decide el usuario (avisar de calor y desgaste; anotar siempre con qué reloj se midió).

**2. Lo que puede probar la IA (PC primero, consola después)**
- ⬜ Tiroteos a 60 imágenes. Orden de costes (`profphase`): `o_player_Draw_73` 1,8 · `o_enemy_Step` 1,8 · `o_player_Draw_0` 1,4 · `o_garbage_Draw` 1,3 · `o_enemy_Alarm_1` 1,1 · `o_enemy_gun_Step` 1,0 · `o_door_Step` 1,0. Medido en la .48 (PCH-1001, ✅, 16-12, `profdibujo` sin apagar el código nativo), tiroteo en `rm_19_manufactory`: dibujo 8,5-9,2 ms por imagen = eventos Draw 4,2-4,6 (130 eventos) · fondos delante 1,3-1,5 · orden de elementos 0,8 · fondos y suelo (`o_staff_drawner`) 0,7 · GUI 0,6 · resto <0,5. El suelo mide 130-330 piedras con solo 30-45 a la vista; la sangre estaba vacía: **ahí no hay más de 0,7 ms que ganar, no se toca.** Con `profphase` (inflado, lógica 19 ms) lo ligado a enemigos (`o_enemy_Step`, `gun_Step`, `Alarm_1`, `patrolling`) pesa ~25 % de la lógica (≈1,5-2 ms reales). Ojo: en PC (🖥️) esa lógica parecía solo ~55 µs de ~2900, y **la proporción del PC engaña** en la Vita. Con el muestreador (`save/sampler`, casi sin frenar) el tiroteo de `rm_19_manufactory` queda plano: lógica 55 %, dibujo 40 %, y ningún script pasa del 3 % (`o_bullet_44_Step` 3,0 · suelo 2,8 · `scr_bot_pathstart` 2,3 + `mp_grid_path` 2,3 · textos con borde y `scr_translate` ≈ 6 en total). Hecho: `draw_text_outline` y `_transf` en C++ (8 textos a 45°, mismo dibujo; 🖥️ huellas e imagen idénticas en 4 salas, con y sin atajos), sin cambio medible en la .48 (46,3 imágenes en `rm_19`, antes 45,9). `save/profscript` (nombre de un script) con `profphase` o `perfverbose` saca qué funciones gasta dentro de él. **Dato clave (16-12, .48, ✅):** mirando segundo a segundo, el tiroteo **ya va a 60 la mayor parte del tiempo** (mediana 60 imágenes en `rm_2` y 59 en `rm_19`; ≥58 en 70 % de los segundos de `rm_19`). Las medias de 46-48 las arrastran los reinicios al morir (0,3-0,5 s cada ~5 s en la prueba) y los picos. Por eso lo que falta es **el coste de entrar a la sala**, no la lógica de enemigos. Hecho el 16-12: camino de `mp_grid_path` recordado por origen/destino/rejilla (🖥️ idéntico; sin él, cada búsqueda recorre media rejilla), una búsqueda de camino por paso en vez de dos y borde de texto con 4 pasadas en vez de 8 (recortes, `sinatajos12` los quita): `rm_2` 46,7 → 48,9 y `rm_19` 46,3 → 47,4 imágenes de media. `collision_point` con rejilla se probó y **se descartó**: la rejilla se reconstruye cada vez que algo se mueve y en PC era más lenta. Balas (16-12): `collision_point` usa la rejilla por zonas que ya tenía `place_meeting` cuando el objetivo tiene 32 o más instancias (mismo orden, `VS_SINREJPUNTO=1` la apaga). 🖥️ huellas e imagen iguales en rm_2, rm_19, rm_32 y rm_hell_4. ✅ Vita (.48): rm_2 49,0 y rm_19 48,8 imágenes/s de media con los reinicios (antes 50,6 y 48,1): dentro del ruido, sin mejora clara. Eventos Draw (16-12, .48, ✅): se probó no ejecutar fuera de la vista (700 px de margen) los 48 objetos cuyo Draw solo dibuja sprites; los eventos bajaron de ~134 a 110-126 por imagen pero **el tiempo de eventos Draw quedó en 4,6 ms**: lo que cuesta son los que sí se ven (jugador, marcador, escombros). 🖥️ idéntico, pero se descartó y se quitó. **Recorrido de salas (16-12, .48, ✅, 129 salas de 6 s con botones al azar y modo dios, sin las del DLC; `work/tour_salas.txt`):** 97 a 60 pasos/s; 10 a 30 por diseño (prólogos, mapa, final) y 22 de juego por debajo de 60; la peor, `rm_hell_2` (51 pasos, 60 % de imágenes perdidas, lógica 14 ms). Muestreo de `rm_hell_2`: `collision_line` 13 % de las muestras; `lineHits` probaba cada píxel con `pointInInstance` y ahora prepara la instancia una vez (`Game::lineInInstance`, 🖥️ huellas e imagen idénticas en 4 salas, `VS_LINEAVIEJA=1` lo apaga): bajó a 4,5 %. **Corrección (16-12):** un recorte que probé en `o_enemy` Alarm 1 (ver y oír) **dejaba a los enemigos inertes**: tras la primera llamada ya no volvía a ejecutarse (en PC, 1 llamada en 1500 pasos). Las «mejoras» de la .48 (`rm_hell_2` a 59 imágenes, lógica de 14 a 10 ms) eran falsas porque los enemigos no hacían nada. Se quitó. Con la lógica real y solo la línea rápida, `rm_hell_2` queda en ~40 imágenes/s como antes (🖥️ sin atajos: huellas e imagen idénticas al programa anterior en 4 salas). Para comprobar que los enemigos actúan: `--profcode` en PC debe dar ~8 llamadas por paso de `o_enemy_Alarm_1` en `rm_hell_2`. Siguen por debajo, ya sin el recorte roto: las 22 salas de la lista (`work/tour_salas.txt`), con `rm_hell_2` la peor (~40 imágenes/s en tiroteo). `VS_CONTEO=1` saca cada 300 pasos el recuento de instancias por objeto. **Calidad gráfica (16-12, .48, ✅):** el juego trae «Calidad gráfica» Alto/Bajo en video (`global.quality`: con Alto las sombras llevan varias capas). En la Vita, sin valor guardado, arranca en **Bajo** (`ini_read_real` en `fn_core.cpp`; `sinatajos12` lo deja en Alto, y lo que elija el usuario en el menú se guarda). Tiroteo de 90 s: `rm_2` 50,4 → 51,5 y `rm_19` 46,2 → 48,7 imágenes/s; la imagen sigue bien. Resolución y texturas: la espera de GPU en tiroteo es de 1-4 ms con dibujo de 8-9 ms, así que son CPU-bound; una resolución menor no sube las imágenes. El menú **Controles** del juego solo reasigna teclas del teclado (el mando lleva botones fijos `gp_*` puestos en `o_logo_Create_0`); no hay pantalla de mando. **Menú MODS y controles (16-12, .48, ✅ la pantalla; ⬜ jugarlo con las manos):** el motor traía el menú MODS de SeaSaltVita pero no estaba conectado; ahora **SELECT (tocar y soltar) lo abre**: Fuente (la original, 4 del sistema y las 15 TTF libres de `motor/vita/fuentes`, también las `.ttf` que se pongan en `ux0:data/12b6/fuentes`), Tamaño del texto, Botones, Panel trasero y **Controles** (siete acciones: disparar, amartillar, acción, cambiar arma, recargar, lanzar dinamita, autoapuntar; cada una a cruz, círculo, cuadrado, triángulo, L, R o panel trasero izq./der.; se guarda en `save/mods.ini` como `mapa12`). De fábrica: R dispara, L amartilla, ✕ acción, ○ cambia arma, □ recarga, panel trasero der. dinamita, panel trasero izq. autoapunta. **Cambio:** SELECT ya no lanza la dinamita (abre MODS). TRUCOS (SELECT+L+R) está apagado: es de otros juegos. Fuentes TTF: 🖥️ y ✅ en la .48 se ven en el menú y en partida (se agrandan un 15 %); la lista sale del orden alfabético, así que añadir o quitar `.ttf` cambia los números en `mods.ini`. El VPK las lleva en `fuentes/`. `save/dlcmenu` devuelve el anuncio de The Apostles y el de Switch del menú principal (quitados por petición, para cuando se compre el DLC).
- ⏸ PENDIENTE (decidido 16-12), Salas bajo 60 con los enemigos despiertos (16-12, .48, ✅ recorrido de 20 salas, 900 imágenes, `monkey` y `godmode`; el recorrido de 129 salas de antes se hizo con los enemigos inertes por `natVer` y ya no vale): `rm_hell_2` 34 · `rm_42_mormon_camp` 36-37 · `rm_gang_house` 37-39 · `canyon` 43-53 · `rm_59_endgame` 49 · `rm_48_huston_cemetery_2` 52 · `rm_0` 54 · `rm_14_Laredo_3` 53 · `rm_5` 54 · `rm_hell_8` 57; a 60: `rm_tutor_new`, `rm_hell_13`, `rm_18_1_Laredo_City`, `rm_3`, `rm_hell_4`, `rm_bar`. Nuevo: estela de las gotas de sangre (`o_blood_part_Draw_0`) nativa en `fn_12b6.cpp` (`natSangre`; `VS_SINSANGRE=1` usa el original); en PC las huellas y la imagen salen idénticas a las del original en 3 salas, y en la Vita `rm_hell_13` pasó de 35-42 a 60 (otra partida, otros enemigos vivos: confirmar). Las piedras del suelo (`natSuelo`, 41 sprites de 260x229 por imagen en `rm_48_huston_cemetery_2`) no pesan: quitarlas no cambió nada. Lo que queda es lógica de enemigos repartida (`collision_line` 4-12 %, `scr_raysee`, `o_enemy_Alarm_1`, `o_smoke_Step_0`, `scr_motion_map`), sin un culpable único; el atajo que queda es atender menos a los enemigos lejanos, y el usuario ya vio que tocar su vista y oído los deja inertes (`natVer`), así que no se hace sin probarlo a mano. Ojo: reinstalar el VPK sin datos borra `vsdata`; en la .48 se instala `build/personal/12b6_personal.vpk` (`tools/vpk_personal.py`) y se sube el `eboot.bin` nuevo con `EBOOT=1 EB=build/vita_aot`.
- ⏸ PENDIENTE (decidido 16-12): Entrada a sala (16-12, .48, ✅): `scr_translate` recordado por número, idioma y botones (era ~90 ms por entrada) y emisores de sonido con el primer hueco recordado (669 por sala). En `rm_19` la entrada media pasó de 417 a 188 ms (reinicios 155-190 ms; la primera, ~390) y en `rm_2` de 221 a 144 ms; 🖥️ huellas e imagen idénticas con y sin el recuerdo (`VS_SINTRAD=1`). Después, `mp_grid_add_instances` prepara cada caja una vez para todas sus casillas (🖥️ idéntico con `VS_CELDAVIEJA=1`): reinicios de `rm_2` ~77 ms y `rm_19` ~175 ms (quedan: 1100 eventos create, la rejilla ~50 ms, cajas y piedras). **La primera entrada sigue en 350-390 ms** (la rejilla desde cero, 245 ms, no cambió); solo se esconde precargándola mientras se carga la sala anterior, y es un tirón único al entrar.
- 🔶 PRIORIDAD (16-12). Cargador de texturas en segundo plano: **ya existe y está activo** (`gfx.cpp`: hilo, cola, precarga de la sala y de las vecinas; descompresión en otro hilo apagada a propósito, medida peor). En el recorrido de 20 salas (.48, ✅) solo hay 4 segundos limitados por lectura de la tarjeta: `rm_menu` (11 imágenes), `rm_tutor_new` (39 y 1; 1,7 s en frío) y `rm_hell_2` (30). Falta decidir qué mejorar: lectura en frío (~120 ms por página de la tarjeta).
- ✅ VRAM revisada (16-12, .48 con CapUnlocker, recorrido de 20 salas, 5 min): los «0,9 MB libres» son solo la VRAM, que se llena a propósito como caché de texturas; el resto va a otras zonas de memoria y `gpu libre` (todas juntas) no bajó de 102 MB. 115 páginas (117 MB) cargadas de 189 MB posibles (presupuesto 156 MB), 0 expulsadas y 0 fallos de subida en los 279 informes. RAM libre de vitaGL 114 → 77 MB y se estabiliza. Falta ⬜ repetirlo en una consola sin CapUnlocker (límite 381 MiB de RAM y 112 MiB de VRAM) y en una sesión larga: ahí sí podrían aparecer expulsiones y tirones al volver a salas.
- ✅ `effect_create_above` / `_below` (16-12, 🖥️): el juego solo lo usa con `ef_ring` en dos eventos (`o_pointer_Other_50` y `o_perkadder_signer_Other_50`: anillo blanco, tamaño medio). `fn_12b6.cpp` dibuja un anillo de 24 segmentos que crece y se desvanece en 15 pasos (`efectosDibuja`, llamado desde `fn_draw.cpp`). Con un disparo de prueba en `rm_2` se ve el anillo; es una aproximación, no el efecto exacto de GameMaker, y no he visto ninguno de los dos eventos disparados en el juego ni en la Vita (⬜).
- 👤 LO PRUEBA EL USUARIO: Recorrido automático de todas las salas (`monkey` + `godmode`) con una línea de resultado por sala, y comparar los `[aviso]` con y sin cada cambio.
- 👤 LO PRUEBA EL USUARIO: Actos 1 a 4 completos, tiendas, sombreros, arena, modo infierno, mapa, trenes, balsa y diligencia.
- 👤 LO PRUEBA EL USUARIO: Sesión de 60 minutos o más con botones al azar: la memoria debe estabilizarse (fugas).
- ⬜ Crear `docs/TESTING.md` con cada herramienta de prueba (`tools/va.sh`, `prueba.sh`, `compara.sh`, `compara2.sh`, archivos de `save/`).

**3. Mejoras comunes de los otros proyectos** (apagadas, el juego es idéntico; se comprueba con huellas). El motor viene de SeaSaltVita y ya trae el código (`debugtour.cpp`, `bossrush.cpp`, `logros.cpp`, menú en `main_vita.cpp`), pero **ninguna está comprobada en este juego**:
- ✅ Menú **MODS** (SELECT), visto en la Vita (16-12): Fuente (original, 4 del sistema y los `.ttf`), Tamaño, Botones, Panel trasero y Controles (remapeo). Se guarda en `save/mods.ini`. El remapeo falta probarlo con las manos.
- 🚫 Menú **TRUCOS**: se queda apagado (decidido 16-12).
- 🔶 **Logros locales** (16-12, 🖥️): la tabla de 12B6 está hecha (49 logros: tutorial, 3 actos y fin, dinero, las cinco mejoras, bajas por arma, caza, botellas, diálogos saltados, encargos y sombreros; `logros_tabla.inc`). Los ids son los del juego (`scr_ach_set` → `steam_set_achievement`), se guardan en `save/logros.ini` y el aviso sale a 1920x1080 (probado con un logro forzado: «Bandido»). Falta ⬜: verlo en la Vita, comprobar cuándo se dispara cada uno jugando (contadores de bajas, botellas, diálogos) y la pantalla de logros del menú de pausa. Los nombres son del port, no los de Steam.
- 🚫 CANCELADA (16-12): traducción completa.
- 🚫 CANCELADO (16-12): Boss Rush y modo Nivel 1.
- 🚫 CANCELADO (16-12): Masterquest.
- 🚫 CANCELADO (16-12): letras chinas.

**4. Publicar** (guía 08)
- ⬜ Subir la versión en CMake y README (ES y EN) **antes** de compilar la build a instalar.
- ⬜ VPK público (motor, arte propio, traducción sin el texto original): mirar dentro con `unzip -l`, anotar tamaño y SHA-256. El VPK con datos es personal y no se comparte.
- ⬜ Probarlo en la Vita; si no, las notas lo dicen. Notas en `docs/PUBLICAR.md`.
- ⬜ Revisar privacidad (sin IP, rutas de usuario ni correo en el repo), rama → `main` → etiqueta anotada → push. La release en la web la crea el usuario.
- ⬜ Documento de traspaso para cambiar de PC (reglas, estado, recetas, este roadmap) y respaldo de lo que git no guarda: arte personal, `tools/local.env`, configuración del agente.

**Acabado ya hecho (🖥️)**
- Icono y LiveArea personales (13-12): `python tools/livearea_personal.py <carpeta Low>` los saca del arte de tu copia a `motor/vita/sce_sys_personal/`, que git ignora. Sin ver aún en la consola.
- Dibujo «LT / RT» de los diálogos: con mando sale el icono R de la Vita (13-12). Huellas iguales al commit anterior en 4 salas.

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
