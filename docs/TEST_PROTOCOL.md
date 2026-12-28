# Protocolo de validación Amiga / emulador

Registrar equipo, ROM/Kickstart, entorno Workbench/ADF, controlador MIDI y versión TEST, preset, configuración y resultado. Distinguir **PASS**, **FAIL**, **PARCIAL** y **NO PROBADO**. No combinar dos cambios funcionales antes de validar el anterior.

## 1. Continuidad de MIDI y GUI (prioridad TEST11C)

- [ ] Probar primero TEST10D, luego TEST11A y finalmente TEST11C con el mismo preset sostenido. Arp OFF: mantener nota/acorde por MIDI CH1, abrir el menú superior, abrir Settings y mantenerlo abierto.
- [ ] Con notas MIDI sostenidas, cambiar RATE, sync, división y ARP ON/OFF por separado; no atribuir a la UI el reset de voces que es parte del cambio intencional de modo.
- [ ] Seleccionar 50, 25, 12,5 y 6,25 repetidamente; comprobar asterisco y texto. No debe quedar texto anterior ni parpadear toda la ventana.
- [ ] Close manteniendo una nota desde MIDI: la nota debe seguir sonando hasta el Note Off.
- [ ] Repetir Close con ARP activo y acorde sostenido, libre y Sync MIDI; luego soltar todas las notas. No debe haber corte ni nota colgada.
- [ ] Reabrir Settings; deben seguir las selecciones. Reiniciar; vuelve al default.
- [ ] Comprobar otros menús y navegación original.

## 2. Regresión MIDI y selección

- [ ] CH1 Note On/Off, velocity 0, rápido retrigger, varias notas simultáneas, repetición y liberación en distinto orden.
- [ ] Confirmar que mensajes de notas de otros canales no disparan el sintetizador en CH1.
- [ ] +/− desde pantalla Instruments y Keyboard: atravesar 098, 099, 100, 120, originales, final 130; envolver en ambas direcciones. No cambiar de pantalla.
- [ ] Program Change wire 0, 98, 99, 119, 120, 127; comprobar un preset conocido y esperar carga completa antes de las notas.
- [ ] Abrir instrumento por menú normal: samples y MIDI siguen accesibles.
- [ ] Probar LFO/portamento/EG con presets conocidos; escuchar A/B V1 frente a V2.

## 3. ARP y temporización

- [ ] Seleccionar un instrumento de síntesis sostenido. ARP OFF = acorde; ON = una nota por paso en orden ascendente.
- [ ] Usar 3–4 notas por MIDI, soltar una intermedia, añadir otra, liberar todas, retomar.
- [ ] Repetir en teclado de emulación y teclado Amiga real; registrar exactamente qué combinación falla física. No modificar el motor por problemas de matriz sin confirmación MIDI.
- [ ] Medir los cuatro Free rates y registrar frecuencia real.
- [ ] Usar emisor de reloj MIDI estable a 120 BPM y luego otro tempo; medir las seis divisiones frente a la tabla de `TECHNICAL.md`. Verificar especialmente T vs regular mediante contador de pasos, no solo oído.
- [ ] Enviar Start, Stop, Continue y combinar reloj con notas/running status. Registrar si un paso se pierde o varias fronteras se acumulan.
- [ ] Confirmar que el ARP no altera reproducción de score. Probar cambio de instrumento con notas liberadas.

## Plantilla de resultado

```text
TEST:
Fecha / equipo:
Entorno: Workbench ZIP / ADF
Kickstart / configuración:
Teclado o MIDI (dispositivo y canal):
Preset:
ARP / rate / división / BPM:
Caso:
Esperado:
Observado:
PASS / FAIL / PARCIAL / NO PROBADO:
Captura o log:
```
