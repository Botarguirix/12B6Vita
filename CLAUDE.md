# 12 is Better Than 6 → PS Vita
- Hablar en español y con palabras sencillas. Estado y pasos: `docs/ROADMAP.md` (leerlo primero). Reglas comunes: `..\RoAVita\_VitaComun\conocimiento\00_INDICE.md` (solo leer).
- Código en `motor/` (copia adaptada del motor de SeaSaltVita; no modificar el original), herramientas en `tools/`, datos del juego y derivados en `work/` y `build/` (nunca en git ni en un VPK compartido).
- Solo la copia legal de Steam (App 410110, build 3612466, versión «Low»). El DLC se comporta como no comprado.
- Nunca decir "funciona" sin verlo en la Vita. Cifras de PC y de consola, separadas.
- Relojes: el juego pide como mucho 444/222 MHz; más, solo el usuario con PSVshell.
- Nada de commit o push sin permiso.
- Meta: 60 fps. El usuario permite recortes de sprites, efectos y partículas y atajos de lógica (08-12-2026): desactivables y sin romper la partida.
- Consolas: las compartidas se anotan en la memoria local, nunca IP ni datos personales en el repositorio. Antes de usar una, `tools/va.sh system snapshot` y mirar `foreground`.
