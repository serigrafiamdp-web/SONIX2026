# SONIX 2026 — MIDI & Arpeggiator

Proyecto de RicoSerigrafia para ampliar el uso de **Aegis Sonix 2.0 (1987)** como sintetizador en Amiga, en particular en **Amiga 1200** y emulación. Se conserva el motor de síntesis, la identidad y la interfaz del programa original; el trabajo es una serie de parches experimentales sobre una copia propia, no una reimplementación ni una distribución oficial de Aegis.

## Estado al 28/12/2026

| Referencia | Estado | Motivo |
|---|---|---|
| **TEST10D** | PASS del usuario | Base de recuperación con arpegiador y MIDI Clock. |
| **TEST11A** | PASS parcial | El usuario confirmó que abrir el menú ya no interrumpe MIDI; Close quedó pendiente. |
| **TEST11B** | REGRESIÓN UI | Redibujo parcial: el texto nuevo se superpone al anterior. Close aún corta MIDI. |
| **TEST11C** | PENDIENTE DE PRUEBA | Corrección de borrado de texto y cierre del diálogo. Es la última entrega, no una versión estable confirmada. |

No se modificó audio ni código del programa en la tarea de archivado. Se recuperaron las entregas existentes y se verificaron sus bytes. Las pruebas estáticas de este repositorio no sustituyen una prueba con el Amiga real.

## Funcionalidades trabajadas

- MIDI IN en canal 1; rango de notas, Note Off, retrigger y recepción serial.
- 120 instrumentos propios de síntesis, con dos ediciones. La versión V2 conserva las ondas originales de V1 y diversifica LFO, portamento, envolventes y filtro.
- Selección de instrumento con **+ / − del teclado numérico** sin salir de la pantalla activa; selección de 130 instrumentos nativos (120 nuevos y 10 originales).
- Program Change MIDI en canal 1 (mensaje C0, **no** Control Change).
- Arpegiador global para instrumentos de síntesis: notas sostenidas desde teclado o MIDI, orden ascendente, una voz con cambios de tono legato.
- Rate libre 6,25 / 12,5 / 25 / 50 Hz y sincronización MIDI Clock con subdivisiones y tresillos.
- Menú Arpeggiator → Settings; redibujo e independencia de la recepción MIDI respecto de la interfaz, todavía en pruebas.

## Documentación

- [Historia completa y estado por TEST](docs/CHANGELOG.md)
- [Arquitectura, MIDI y arpegiador](docs/TECHNICAL.md)
- [Cómo reconstruir un Workbench y gestionar ADF](docs/BUILD.md)
- [Plan de pruebas manuales](docs/TEST_PROTOCOL.md)
- [Pendientes y método de trabajo](docs/ROADMAP.md)
- [Inventario de archivos históricos (SHA-256)](docs/ARCHIVE_INDEX.csv)
- [Notas técnicas originales de las entregas](docs/historical/)
- [Manifest de parches por versión](patches/manifest.json)

## Recuperar una versión local

Se necesita el ZIP base original `Sonix_2.0_Workbench.zip`, que no se distribuye en este repositorio. Los parches se aplican al material que ya posee el usuario, **no** a cualquier edición de Sonix 2.0. Python 3, sin dependencias externas:

```bash
python tools/build_workbench.py TEST10D --base /ruta/Sonix_2.0_Workbench.zip --out ./Sonix_TEST10D_local.zip
python tools/build_workbench.py TEST11C --base /ruta/Sonix_2.0_Workbench.zip --out ./Sonix_TEST11C_local.zip
```

El script comprueba la huella SHA-256 de la base, de cada archivo modificado y del banco. No modifica el ZIP original; produce uno nuevo. Se comprobó que **18 entregas ZIP reconstruyen exactamente los bytes de todos los miembros no-directorio**; otras dos etapas (TEST04A/B) se recuperaron de ADF. No promete reproducir las cabeceras ZIP, fechas o compresión del original.

## Organización

```text
docs/             historial, referencia técnica, pruebas y pendientes
docs/historical/  notas y mapas originales de las versiones
patches/          20 parches independientes contra la misma base
banks/            bancos V1 y V2 propios, catálogos y notas
tools/            herramientas de aplicación/generación de deltas
tests/            comprobación estática con el archivo privado
```

## Distribución y preservación

El repositorio es público: incluye solo parches incrementales respecto de una base identificada, instrumentos propios y documentación/herramientas del proyecto. No incluye ejecutables completos, discos de arranque, muestras ni partituras del producto original. Los ZIP Workbench y ADF históricos completos se conservan por separado en el archivo privado del usuario; sus nombres y hashes están aquí para identificación y recuperación. Los derechos del producto original corresponden a sus respectivos titulares; el proyecto no es oficial.
