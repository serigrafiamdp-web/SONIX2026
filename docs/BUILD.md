# Recuperación y compilación de una entrega local

## Workbench

1. Mantener una copia intacta del archivo propio `Sonix_2.0_Workbench.zip`. Su hash exacto está en `patches/manifest.json`.
2. Clonar/copiar este repositorio. No se necesita ningún otro software de composición ni emulación para obtener el ZIP.
3. Aplicar una versión con Python 3 (ejemplo desde la raíz):

```bash
python tools/build_workbench.py TEST11C --base /ruta/Sonix_2.0_Workbench.zip --out /ruta/nueva/Sonix_2.0_TEST11C_local.zip
```

4. Descomprimir el ZIP nuevo en una carpeta separada del Amiga o el emulador y abrir Sonix desde Workbench. Mantener TEST10D como copia funcional.
5. El script no reemplaza archivos de entrada y falla si la huella de base es incorrecta o si el resultado ya existe. No mezclar componentes de distintas versiones.

El manifest contiene 20 etapas. Cada delta es acumulativo/independiente contra la misma base: no es necesario aplicar TEST02, TEST03, etc. sucesivamente. El archivo resultante preserva el contenido de los miembros históricos, no la compresión, metadatos ZIP ni orden exacto. TEST04A y TEST04B se reconstruyen como variante Workbench a partir de sus componentes extraídos de ADF, no como imagen de disco idéntica.

## ADF

Los ADF históricos completos están preservados en el archivo privado del usuario, por lo que para repetir exactamente una prueba hay que usar el ADF identificado en `ARCHIVE_SHA256.txt`. Todos los ADF recuperados son de 901.120 bytes (880 KiB) y DOS0/OFS. Se verificó la cadena de bloques de datos, longitud y checksum OFS de sus archivos. Los componentes y bancos de los ADF recientes coinciden byte a byte con los Workbench correspondientes.

El script de este repo construye **solo Workbench ZIP**, no reempaqueta un ADF arrancable. Para obtener un ADF nuevo, trabajar sobre una copia personal del disco base con herramientas apropiadas de AmigaDOS/OFS, copiando los tres componentes de la versión, los 120 presets y el índice cuando corresponda. Confirmar espacio, integridad, arranque y equivalencia de archivos antes de la prueba. No editar offsets de ADF como si fueran offsets de Sonix.code.

## Prueba de integridad histórica

Si está disponible el directorio privado de ZIP y ADF:

```bash
python tests/verify_archive.py /ruta/archivo_historico
```

Comprueba todos los miembros no-directorio de 18 Workbench ZIP históricos, más hashes de componentes de TEST04A/B, y los SHA-256 de los archivos presentes. La sección de archivo privado contiene el inventario completo; esta prueba no abre Sonix ni genera audio.

## Crear un delta nuevo

```bash
python tools/make_delta.py original.bin modificado.bin nuevo_delta.json
```

Este formato soporta escrituras por offset y extensiones para binarios del mismo tamaño o mayores. Registrar los deltas bajo un nuevo TEST y actualizar `patches/manifest.json` solo después de verificar hashes y de documentar notas del cambio. Si hay inserciones/reubicaciones extensas o reducción de tamaño, evaluar otro formato y pruebas: no forzar la herramienta.
