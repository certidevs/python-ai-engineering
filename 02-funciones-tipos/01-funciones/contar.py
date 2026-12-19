import csv

with open("datos/mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))


def contar_urgentes(canal):
    urgentes = [m for m in mensajes if m["canal"] == canal and m["urgencia"] == "alta"]
    return len(urgentes)


total = contar_urgentes("Web") + contar_urgentes("Correo")
print(total)
