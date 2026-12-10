# Evidencia de inventario v2

## Muestra con archivos del mismo nombre

Comando:
python mes-01-02-python-git-sql/semana-01/inventario_v2.py "datos/expediente_prueba/prueba_rutas_v2"

Salida:
Se encontró la carpeta: datos\expediente_prueba\prueba_rutas_v2
anexos\acta.pdf 1203118
Modificación: 2023-12-15 10:25:30.580000
contratos\acta.pdf 64388929
Modificación: 2024-02-01 15:42:12
Total de PDF: 2

Resultado: ambos archivos se distinguen por su ruta relativa.

## Contraste de fecha

Carlos comparó la fecha de PGD_AGN_2018.pdf con el campo
Modificado de Propiedades de Windows.
Coincidencia: 15 de diciembre de 2023, 10:25:30.
Las fracciones de segundo no se compararon.

## Validaciones

- Sin argumento: Debes Indicar Una Carpeta Como argumento
- Ruta datos/carpeta_inexistente_prueba:
  La carpeta no existe o no es una carpeta

## Límites

La fecha mostrada es la modificación del archivo, no la fecha
del documento ni una prueba de su orden dentro del expediente.
Pruebas de v2 realizadas en Windows; prueba en Mac pendiente.
