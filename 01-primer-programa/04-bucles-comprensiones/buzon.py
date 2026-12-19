import csv
from collections import Counter
from pathlib import Path

with open("datos/mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))

urgentes = [mensaje for mensaje in mensajes if mensaje["urgencia"] == "alta"]
por_canal = Counter(mensaje["canal"] for mensaje in mensajes)
en_orden = sorted(mensajes, key=lambda mensaje: (mensaje["urgencia"] != "alta", mensaje["fecha"]))

lineas = [f"{len(mensajes)} mensajes, {len(urgentes)} urgentes"]
for canal, cuantos in por_canal.most_common():
    lineas.append(f"{canal}: {cuantos}")
for puesto, mensaje in enumerate(en_orden, start=1):
    hora = mensaje["fecha"][11:]
    lineas.append(f"{puesto}. {hora} [{mensaje['urgencia']}] {mensaje['texto'][:60]}")

Path("resumen.txt").write_text("\n".join(lineas), encoding="utf-8")
print("\n".join(lineas[:13]))
