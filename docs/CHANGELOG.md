# Historial de desarrollo

Reconstruido a partir de las entregas recuperadas y las respuestas de prueba del usuario, principalmente del 16–17/12/2026. El estado refleja evidencia disponible, no un nuevo ensayo en hardware.

Leyenda: **PASS** = prueba explícita del usuario; **parcial** = una función confirmada con observaciones; **histórico** = artefacto verificado, sin PASS inequívoco conservado; **pendiente** = no se conserva confirmación de ejecución.

| Etapa | Aporte / cambio | Estado |
|---|---|---|
| Base 2.0 | Copia original de Sonix 2.0; preparación Workbench y ADF, punto de referencia. | Histórico |
| MIDI_CH1 | Filtro de canal 1 en Keyboard / MIDI.kybd. | Histórico |
| TEST02 | Experimento CH1 y transposición +24. | Histórico |
| TEST03 | Segunda variante de CH1 +24 (controlador ampliado). | Histórico |
| TEST04A | Variante canal 1 sin +24, recuperada del ADF corregido. | Histórico |
| TEST04B | Variante CH1 +24, alternativa recuperada del ADF corregido. | Histórico |
| TEST05A | Corrección de Note Off; modificación de Sonix.code. | Histórico |
| TEST06A | Retrigger en canal 1; atención a acordes, notas colgadas y liberación. | Histórico |
| TEST07A_SERIAL | Ajuste de recepción serial; mantiene el núcleo de TEST06A. | Base de la etapa de bancos; acordes MIDI problemáticos posteriormente resueltos según el usuario. |
| TEST07A_BANK | 120 instrumentos originales V1 añadidos a Workbench. | Base funcional usada en nuevas pruebas. |
| TEST08A | +/− numérico y Program Change CH1 en selector compartido; 140 entradas inicialmente. | Parcial: seleccionaba, pero cambiaba a pantalla Keyboard. |
| TEST08B | Conserva la pantalla activa; nueva llamada del selector. | PASS |
| TEST09A | V2 de los 120 instrumentos: modulación, LFO, portamento, filtro, EG. | PASS del usuario para el banco; detectó que selector paraba en ~99/100. |
| TEST09B | Selector limita recorrido a 130 instrumentos nativos de síntesis. Excluye instrumentos MIDI y muestras. | Corrección entregada; sin PASS aislado explícito. |
| TEST10A | Ventana Arpeggiator/Settings, tasas y divisiones. Solo interfaz. | Parcial: ventana abre; motor aún no implementado. |
| TEST10B | Motor ARP experimental controlado por MIDI CH1. | Histórico: el usuario no percibió el efecto/indicadores aún; corregido en siguiente prueba. |
| TEST10C | Corrige indexado de botones y rate; permite notas de teclado físico y MIDI. | PASS (prueba del usuario); limitación de matriz física observada. |
| TEST10D | Sync MIDI Clock, división, Start/Continue/Stop. | PASS; ADF solicitado, entregado y probado. |
| TEST11A | Poll MIDI antes/después del despertar GUI; mejora continuidad al abrir menú. | PASS parcial: abrir menú deja de interrumpir MIDI. |
| TEST11B | Mantiene ventana de configuración abierta; actualiza solo grupo de controles modificado. | Regresión: textos sobreimpresos y Close aún interrumpe MIDI. |
| TEST11C | JAM2 para status, restaura pen/modo; en salida modal reemplaza llamada de release por poll MIDI. | Pendiente: entregado, verificado estáticamente. No marcar PASS. |

## Hitos comprobados

- TEST08B: reconocido por el usuario como PASS tras corregir el regreso a otra pantalla.
- V2: el usuario aprobó los instrumentos con mayor modulación; el problema de selección de más de 99 entradas motivó TEST09B.
- TEST10C/10D: el motor arpegiador y MIDI se probaron con éxito. No confundir la limitación del teclado Amiga físico con un fallo confirmado del arpegiador; en emulación se reportó mejor detección de acordes.
- TEST11A: abrir el menú deja de cortar la señal MIDI.
- TEST11B: el usuario informó directamente los dos fallos de actualización de texto y Close.
- TEST11C: es la versión que corresponde probar antes de agregar funciones nuevas.

Se conserva el número TEST en los nombres históricos, aunque TEST07A tenga dos entregas (serial y banco). No se renumeró nada. Los sufijos SERIAL/BANK en los manifests solo desambiguan estas dos ramas.
