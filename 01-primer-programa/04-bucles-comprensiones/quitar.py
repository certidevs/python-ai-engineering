import csv

with open("datos/mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))

for mensaje in mensajes:
    if mensaje["urgencia"] == "alta":
        mensajes.remove(mensaje)

for mensaje in mensajes:
    if mensaje["urgencia"] == "alta":
        print("Sigue ahí:", mensaje["mensaje_id"], mensaje["texto"])
