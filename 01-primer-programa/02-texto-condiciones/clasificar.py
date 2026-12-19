import csv

with open("datos/mensajes.csv", encoding="utf-8") as fichero:
    mensajes = list(csv.DictReader(fichero))

aciertos = 0
for mensaje in mensajes:
    texto = mensaje["texto"].lower()
    if "€" in texto or "cobrado" in texto or "factura" in texto or "tarjeta" in texto:
        categoria = "cobro"
    elif "envío" in texto or "paquete" in texto or "dirección" in texto:
        categoria = "envio"
    elif "roto" in texto or "garantía" in texto or "enciende" in texto:
        categoria = "garantia"
    elif "devol" in texto or "cambi" in texto or "talla" in texto:
        categoria = "devolucion"
    else:
        categoria = "producto"

    if categoria == mensaje["categoria"]:
        aciertos += 1
    else:
        print(f"{mensaje['mensaje_id']}: la regla dice {categoria} y la persona, {mensaje['categoria']}")

print(f"Aciertos: {aciertos} de {len(mensajes)} ({aciertos / len(mensajes):.1%})")
