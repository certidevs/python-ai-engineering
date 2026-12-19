from buzon.clasificador import clasificar

NUEVOS = [
    ("El GPS pita y no para.", "garantia"),
    ("Las botas me hacen daño en el talón.", "devolucion"),
    ("Sigo esperando al repartidor.", "envio"),
    ("¿Podéis cambiarme la mochila por otra?", "devolucion"),
    ("El enlace de la guía de tallas está roto.", "producto"),
]
for texto, esperada in NUEVOS:
    obtenida = clasificar(texto)
    print("bien " if obtenida == esperada else "FALLA", f"{obtenida:<11}{texto}")
