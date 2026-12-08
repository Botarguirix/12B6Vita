#!/bin/bash
# En WSL, desde la carpeta del proyecto: prueba.sh <etiqueta> <segundos entre capturas>...   EBOOT=1 cambia antes el programa.
# Sube work/vita/p_<etiqueta>/* a save/, lanza, captura, cierra, baja el registro y retira los ficheros de prueba.
A="${VITA_AGENT_SCRIPT:-$HOME/wsl-agent-rivals42.sh}"; T=DOCE00006; D=ux0:data/12b6; W=$(pwd)/work/vita; E=$1; shift
libre() { timeout 60 $A system snapshot </dev/null 2>/dev/null | grep -q '"foreground":{"kind":"none"' || { echo OCUPADA; exit 1; }; }
est() { grep -o '"status":"[a-z_]*"\|"message":"[^"]*"' | tail -1; }
libre; for d in $D $D/save $D/pruebas; do $A fs mkdir --yes $d </dev/null 2>&1 | est; done
[ -n "$EBOOT" ] && { $A fs upload --yes --overwrite $(pwd)/${EB:-build/vita}/eboot.bin ux0:app/$T/eboot.bin </dev/null 2>&1 | est; $A fs stat ux0:app/$T/eboot.bin </dev/null 2>&1 | grep -o '"bytes":"[0-9]*"'; stat -c %s ${EB:-build/vita}/eboot.bin; }
for f in $W/p_$E/*; do $A fs upload --transfer-state /tmp/doce_$$_$(basename $f).json --yes --overwrite "$f" $D/save/$(basename $f) </dev/null 2>&1 | est; done
libre; $A screen on </dev/null >/dev/null 2>&1; $A app launch $T </dev/null 2>&1 | est; n=0
for s in "$@"; do sleep $s; n=$((n+1)); $A screen capture --output $W/${E}_$n.jpg </dev/null 2>&1 | est; done
F=$($A system snapshot </dev/null 2>/dev/null | grep -o '"foreground":{[^}]*}'); echo "$F"; echo "$F" | grep -q $T && $A app close $T </dev/null 2>&1 | est; sleep 4
H=$(date +%H%M%S); $A fs move --yes $D/save/vsrunner.log $D/pruebas/log_${E}_$H.log </dev/null 2>&1 | est; $A fs download $D/pruebas/log_${E}_$H.log $W/log_$E.txt </dev/null 2>&1 | est
$A fs download $D/save/boot.txt $W/boot_$E.txt </dev/null 2>&1 | est
for f in $W/p_$E/*; do for k in 1 2 3 4; do $A fs move --yes $D/save/$(basename $f) $D/pruebas/$(basename $f)_$H </dev/null 2>&1 | grep -q '"status":"ok"' && break; sleep 2; done; done
echo "quedan en save: $($A fs list $D/save </dev/null 2>/dev/null | grep -o '"name":"[^"]*"' | tr "
" " ")"
