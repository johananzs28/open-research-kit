# open-research-kit

[English](README.md) | Español

Herramientas de código abierto y plantillas de trabajo para que otras personas
puedan reproducir los resultados de una investigación científica o clínica.
No se necesitan paquetes externos.

## Por qué creamos este proyecto

Muchos grupos de estudiantes y equipos de investigación independientes,
especialmente en América Latina, dependen de programas de pago o de scripts
dispersos y sin documentación para limpiar datos y revisar la bibliografía.
Con `open-research-kit` puedes consultar, verificar y adaptar cada paso del
proceso en cualquier equipo que tenga Python 3.

## Funciones actuales

- **Limpieza reproducible de archivos CSV** (`scripts/clean_dataset.py`):
  unifica los nombres de las columnas, quita los espacios al principio y al
  final de cada campo, elimina las filas idénticas y detecta los valores faltantes.
- **Registro del proceso**: genera un informe en formato JSON con el número
  de filas de entrada y salida, los duplicados eliminados y la cantidad de
  valores faltantes por columna. Puedes usarlo para documentar la metodología.

## Primeros pasos

Solo necesitas Python 3.9 o posterior y su biblioteca estándar.

```bash
python3 scripts/clean_dataset.py input.csv --output cleaned.csv --report audit_report.json
```

## Prueba con los datos de ejemplo

Desde la carpeta raíz del proyecto, ejecuta este comando con el
[archivo de ejemplo](examples/sample_raw.csv):

```bash
python3 scripts/clean_dataset.py examples/sample_raw.csv --output cleaned.csv --report audit_report.json
```

1. Abre `cleaned.csv`. De las cinco filas originales quedan cuatro porque el
   registro `001` aparecía dos veces. El encabezado `Followup Days` ahora
   se llama `followup_days`.
2. Abre `audit_report.json`. El valor de `duplicates_removed` es 1.
   En `missing_values_by_column` verás que falta un dato en `age` y otro
   en `followup_days`.

El script cuenta los campos vacíos antes de eliminar los duplicados y no
rellena los valores faltantes.
