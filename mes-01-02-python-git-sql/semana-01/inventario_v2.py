import sys
from pathlib import Path
from datetime import datetime

if len(sys.argv) != 2:
    print("Debes Indicar Una Carpeta Como argumento")
    sys.exit(1)

carpeta = Path(sys.argv[1])

if not carpeta.is_dir():
    print("La carpeta no existe o no es una carpeta")
    sys.exit(1)
print(f"Se encontró la carpeta: {carpeta}")
total_pdf = {".pdf": 0,}

for elemento in carpeta.rglob("*"):
    if elemento.is_file() and elemento.suffix.lower() == ".pdf":
        print(elemento.relative_to(carpeta), elemento.stat().st_size)
        fecha_modificacion = datetime.fromtimestamp(elemento.stat().st_mtime)
        print("Modificación:", fecha_modificacion)
        total_pdf[".pdf"] += 1
print("Total de PDF:", total_pdf[".pdf"])
