# Referencia técnica

## Base y alcance

La estructura de Workbench de referencia contiene tres componentes parcheados en distintos momentos:

- `Miscellaneous/Sonix.code`: motor y lógica de interfaz; pasa de 34.664 bytes (base) a 41.050 bytes (TEST11C).
- `Miscellaneous/Keyboard` y `Miscellaneous/MIDI.kybd`: controladores, idénticos entre sí en las versiones verificadas; de 1.532 a 1.640 bytes.
- `Instruments/.fastdir`: índice actualizado con los bancos; datos de 1.066 → 5.626 bytes.
- `Sonix` (loader): 9.768 bytes, no cambió en las 20 etapas recuperadas. Los módulos `.tech`, muestras originales y demás archivos base permanecen intactos en las entregas ZIP verificadas.

Las diferencias están archivadas como escrituras por offset desde el principio de cada archivo, más extensiones al final, con hashes de entrada y salida. Esto **no** es código fuente 68000 reconstruido; son deltas comprobables del trabajo binario que efectivamente existe. No se han recuperado fuentes ASM de las sesiones originales.

### MIDI y selector

- Canal 1; los mensajes de nota entran a la lógica de Sonix.
- Program Change (estado MIDI C0 en CH1), valor wire 0–119 → instrumento 001–120, 120–127 → ocho instrumentos originales. En controladores que muestran 1–128, el número visual corresponde a wire +1.
- El selector local alcanza 130 instrumentos de síntesis: las dos últimas entradas originales no pueden seleccionarse con el único mensaje Program Change de siete bits, pero sí mediante +/−.
- TEST09B corrigió la inserción alfabética de `1.instr` MIDI entre 099/100. Los siete instrumentos sampleados y tres MIDI continúan en el menú normal.
- El índice sigue las selecciones de atajo/Program Change, no las cargas manuales. Enviar el cambio antes de las notas y dejar tiempo para carga del disco; evitar durante un requester de archivos.
- No hay soporte agregado para CC como alias de cambio de programa, Bank Select ni selección MIDI de los restantes dos presets. No confundir CC con Program Change.

### Formato de los presets

Archivo nativo `.instr` de 502 bytes:
- 128 bytes: tabla de onda de oscilador (signed 8 bit).
- 256 bytes: tabla LFO (signed 8 bit).
- 25 palabras de control big-endian (50 bytes).

Los dos bancos originales del proyecto contienen 120 entradas numeradas. En V2 se verificó que coinciden nombres y primeros 128 bytes de todos los presets V1. La edición añade distintos ruteos de LFO (amplitud, pitch, filtro), portamento, EG de filtro, fase, envolventes, velocidad, retardo, sync. Los parámetros son unidades nativas, no Hz ni ms. El LFO es uno por instrumento, no tres LFO independientes. No se agregó un motor FM ni un nuevo filtro resonante.

### Arpegiador

Arquitectura documentada desde TEST10B/10C: mantiene notas físicas y MIDI en rangos separados, selecciona en orden de pitch ascendente y cambia la frecuencia de una voz Paula en legato. La primera nota activa el ataque nativo, la última liberada dispara release. No es playback de score: se evita cuando corre la partitura. Los cambios de preset limpian las notas sostenidas; soltar y volver a pulsar. Mantener OFF como valor inicial. La configuración reside en RAM y se pierde al reiniciar.

El teclado de Amiga real puede no reportar ciertas combinaciones simultáneas; validar el motor con MIDI y comparar usando el mismo acorde en emulador.

### Rate y MIDI Clock

Modo Free: 6,25 / 12,5 / 25 / 50 Hz (aproximados a partir del temporizador existente). Default 25 Hz, división 1/16, ARP OFF. En modo Sync MIDI Clock, F8 son 24 pulsos por pulso de negra. FA Start reinicia la fase, FB Continue reanuda, FC Stop libera la voz de ARP, conserva notas sostenidas. Admite Clock sin transporte antes de un Stop explícito. Realtime es independiente de canal y no altera running status. No hay Song Position Pointer, timeout de reloj ni control del score.

| División | Pulsos F8 por paso | Duración a 120 BPM | Pasos/s a 120 BPM |
|---|---:|---:|---:|
| 1/4 | 24 | 500 ms | 2 |
| 1/8 | 12 | 250 ms | 4 |
| 1/8T | 8 | 166,7 ms | 6 |
| 1/16 | 6 | 125 ms | 8 |
| 1/16T | 4 | 83,3 ms | 12 |
| 1/32 | 3 | 62,5 ms | 16 |

T = tresillo. Son valores teóricos; por ejemplo 1/8T es 1,5 veces más rápido que 1/8. No equivalen a los 50 Hz del modo Free. Pueden coalescer fronteras si llegan varias en un tick del motor; la resolución real depende del polling. Se debe medir la salida, no asumir que todos los ritmos se reproducen idealmente.

### Interfaz y MIDI

- TEST11A: poll original (offset 0x0380), llamada adicional después de Exec Wait (0x03B6), epílogo 0x70FA salta al código añadido 0x9E2A; restaura registros y A2. No hay nuevo procesamiento al nivel de interrupción.
- TEST11B: redibujo de controles sin reabrir el modal. Se observó texto viejo sin borrar; Close conserva la vía original.
- TEST11C: status en JAM2 con fondo blanco pen 1; restaura pen y draw mode. En la salida del modal, reemplaza release keyboard/ARP por MIDI poll tras restaurar ventana. Otros controles conservan su teclado/redibujo. Todo pendiente de prueba runtime.

Estos offsets son de las versiones archivadas, no direcciones absolutas en memoria ni instrucciones para editar un binario cualquiera. Véanse las notas originales en [historical](historical/).
