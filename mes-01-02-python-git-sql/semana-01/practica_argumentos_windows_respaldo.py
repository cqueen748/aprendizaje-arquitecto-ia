import sys
from pathlib import Path

carpeta = Path(sys.argv[1])


print( "Carpeta recibida:", carpeta)
print("Es una carpeta existente:", carpeta.is_dir())

