"""Descarga los datos de Brújula y los deja en la carpeta datos/ del repositorio.

Uso, desde la raíz del repositorio:

    uv run python datos/descargar.py

Baja asistente.zip, lo descomprime y copia su carpeta datos/ junto a este fichero.
Si los datos ya están, no vuelve a bajar nada.
"""

import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

URL = "https://files.certidevs.com/downloads/1866af1a10f4225e/asistente.zip"
AQUI = Path(__file__).resolve().parent
ZIP = AQUI / "asistente.zip"
FICHEROS = [
    "mensajes.csv",
    "formulario.jsonl",
    "pedidos.csv",
    "productos.csv",
    "lineas_pedido.csv",
    "registro_2025.jsonl",
    "existencias.csv",
    "chat_largo.json",
    "casos.json",
    "politicas/envios.md",
]


def descargar() -> None:
    if ZIP.exists():
        print(f"Ya está descargado: {ZIP.name}")
        return
    print("Descargando asistente.zip...")
    with urllib.request.urlopen(URL) as respuesta, ZIP.open("wb") as destino:
        shutil.copyfileobj(respuesta, destino)


def descomprimir() -> None:
    with zipfile.ZipFile(ZIP) as archivo:
        for miembro in archivo.infolist():
            partes = Path(miembro.filename).parts
            if miembro.is_dir() or ".." in partes or len(partes) < 2:
                continue
            if partes[1] == "LEEME.txt":
                relativo = Path("LEEME.txt")
            elif partes[1] == "datos":
                relativo = Path(*partes[2:])
            else:
                continue
            destino = AQUI / relativo
            destino.parent.mkdir(parents=True, exist_ok=True)
            with archivo.open(miembro) as origen, destino.open("wb") as salida:
                shutil.copyfileobj(origen, salida)
            print(f"  datos/{relativo.as_posix()}")


def main() -> None:
    if all((AQUI / fichero).exists() for fichero in FICHEROS):
        print("Los datos ya están en datos/.")
        return
    descargar()
    descomprimir()
    faltan = [fichero for fichero in FICHEROS if not (AQUI / fichero).exists()]
    if faltan:
        sys.exit(f"Faltan ficheros tras descomprimir: {', '.join(faltan)}")
    print("Datos listos en datos/.")


if __name__ == "__main__":
    main()
