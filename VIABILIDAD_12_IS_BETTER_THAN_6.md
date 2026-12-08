# 12 is Better Than 6 en PS Vita: viabilidad

Fecha: 2026-12-07. Steam: app 410110, build 3612466. Solo probado en PC.

> **Actualización 08-12-2026:** el riesgo 1 no existe (el juego baja a 60 pasos por segundo al crear al jugador) y los riesgos 2 y 3 están resueltos en PC. Estado al día: [docs/ROADMAP.md](docs/ROADMAP.md).

## Veredicto: buen candidato, pendiente de medir en la Vita

El juego se convierte sin errores, arranca en PC con un motor propio y tres salas de juego cargan y corren.

| Dato | Valor |
|---|---|
| Motor | GameMaker Studio 1.4, bytecode 16 (VM): la lógica se puede convertir |
| Código | 4038 entradas, 753 KiB |
| Shaders | Ninguno |
| Texturas | Versión «Low»: 126 MiB en DXT5; la sala más cargada usa unos 50 MiB. La «Hi» usa unos 100 |
| Salas | 216, con hasta 1221 objetos |
| Funciones | 334 entradas; faltan 58 en el motor |

## Riesgos

1. **Velocidad: 175 de las 216 salas están hechas para 90 pasos por segundo.** La pantalla de la Vita va a 60, así que habría que
   calcular 1,5 pasos por fotograma, o 3 pasos por fotograma a 30 fps. Es el riesgo principal.
2. Falta la búsqueda de caminos de los enemigos (`mp_grid_*`, `path_add`), además de `font_add`, `instance_change` y acciones antiguas.
3. 67 imágenes grandes de la versión «Low» están guardadas a la mitad y el motor aún no las amplía: la pantalla de idioma sale pequeña.
4. Se apunta con ratón. El juego usa funciones de mando, pero no se han probado. Textos pensados para 1920x1080.

## Lo visto en PC

`tutor5`, `rm_19_manufactory` y `rm_27_indian_camp`: se dibujan suelo, decoración, iconos y sangre. El jugador no se ve vivo: se entró
saltando, sin los datos de una partida. La lógica costó de 1,0 a 1,4 ms por paso en PC, interpretada y sin búsqueda de caminos.

## Prueba decisiva

Añadir las funciones que faltan, jugar el tutorial en PC y medir en la Vita la sala de 1221 objetos a 90 pasos por segundo.
