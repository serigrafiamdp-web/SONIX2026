# Pendientes y reglas de continuidad

## Prioridad 1: cerrar TEST11C

- [ ] Confirmar si JAM2 elimina texto sobreescrito y restaura la apariencia.
- [ ] Confirmar si Close deja de interrumpir la nota MIDI o ARP sostenido.
- [ ] Comprobar que el cambio de release no provoca notas colgadas del teclado local.
- [ ] Si falla, crear TEST11D basado en el último TEST apropiado y realizar un cambio acotado. Si pasa, promover TEST11C como nueva referencia estable.

## Prioridad 2: temporización ARP

- [ ] Medir diferencias 1/8 vs 1/8T y 1/16 vs 1/16T. Comparar con el conteo F8 real.
- [ ] Evaluar más subdivisiones para velocidades altas (p. ej. 1/64), limitadas por resolución del reloj/polling y sin prometer frecuencias superiores antes de probar.
- [ ] Evaluar colas de límites de paso, jitter, latencia y comportamiento del clock al detenerse o desconectarse.
- [ ] Revisar si es necesario sincronizar el modo libre/externo de manera más precisa.

## Prioridad 3: nuevas capacidades (ideas, no implementadas)

- [ ] Mapeo opcional de CC para seleccionar presets o cambiar ajustes, separado de Program Change ya implementado.
- [ ] Modos ARP Up/Down/Up-Down, rango de octavas, gate y latch.
- [ ] Persistir opciones por sesión/parche si resulta viable.
- [ ] Revisar usabilidad con Amiga real, evitar interferencia de GUI y operaciones de disco.

## Método para cada próxima versión

1. Base explícita y con hash. Conservar el último PASS, no sobrescribirlo.
2. Un objetivo principal por TEST; describir el parche, offsets/archivos y lo que no se cambió.
3. Validar estáticamente (tamaños, saltos, tablas, hashes, contenido ZIP/ADF).
4. Entregar Workbench y, cuando sea solicitado, ADF separado.
5. Anotar feedback exacto, equipo y resultado; mantener problemas abiertos hasta PASS del usuario.
6. Archivar el delta, notas y huellas en Git; conservar los archivos completos de distribución en el archivo privado.
7. Si se genera una herramienta o fuente nueva, registrarla junto al parche. No inferir que las versiones antiguas tenían código fuente recuperable si solo existe el binario.

No se ha modificado la lógica del programa durante este archivado. Las nuevas funciones quedan para después de confirmar TEST11C.
