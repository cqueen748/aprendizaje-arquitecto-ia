# Semana 1 · Inventario de PDFs

Estado: inventario_v1.py implementado y probado en Mac y Windows
según las evidencias registradas. Inventario v2 y evaluación formal
de cierre: pendientes.

## Qué aprendí

- Primero debo comprobar la cantidad de elementos recibidos.
  Después consulto la ruta para verificar si corresponde a una
  carpeta existente.
- La cantidad de elementos de una lista es distinta de sus posiciones:
  una lista de tres elementos tiene las posiciones 0, 1 y 2.
- El inventario comienza en la carpeta indicada y recorre sus
  subcarpetas; no cuenta los archivos de las carpetas superiores.

## Qué me costó

- Me costó comprender dónde empieza el recorrido de carpetas.
  Confundía el camino para llegar a una carpeta con las carpetas
  cuyos archivos se cuentan.
- Ahora entiendo que la ruta completa indica la carpeta de inicio:
  el programa cuenta sus PDFs y los de sus subcarpetas, sin subir
  a las carpetas superiores.

## Predicción antes de programar

Si en vez de 150 páginas tuvieras 150 PDFs en una carpeta, ¿qué parte de tu script tendría que repetirse 150 veces y cuál una sola vez al final?

Respuesta conceptual aportada: un registro o conteo por PDF y mostrar el resultado al finalizar. El tutor aclaró que la suma se acumula durante el conteo. Falta la respuesta sobre los valores del contador al encontrar tres PDFs, y falta práctica en código.

## Evidencia

Las pruebas anteriores de inventario_v1.py en Mac y Windows están
registradas en progreso.md. En este repaso expliqué la validación
de argumentos y practiqué la selección de la carpeta de inicio.
La evaluación formal y las pruebas de v2 siguen pendientes.

Plan vigente de esta semana: [PLAN.md](PLAN.md). Las evidencias de preparación se conservan en el [registro de continuidad](../../docs/registros/2026-11-08-continuidad.md).

## Estudio realizado

- Fecha: 7 de diciembre de 2026.
- Recurso: Hello-Python, Brais Moure.
- Tema: listas.
- Tiempo de estudio informado: 1 h 10 min (70 minutos).
- Comprobación parcial: identifiqué tres elementos, las posiciones
  1 y 2 y el error al consultar una posición inexistente.
  Otros contenidos de listas y retención posterior: pendientes.
  