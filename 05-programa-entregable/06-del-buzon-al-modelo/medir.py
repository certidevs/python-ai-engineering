from collections import Counter

from buzon.clasificador import clasificar
from buzon.datos import leer_csv

mensajes = leer_csv("datos/mensajes.csv")
totales, aciertos, fallos = Counter(), Counter(), []
for mensaje in mensajes:
    esperada, obtenida = mensaje["categoria"], clasificar(mensaje["texto"])
    totales[esperada] += 1
    if obtenida == esperada:
        aciertos[esperada] += 1
    else:
        fallos.append((mensaje["mensaje_id"], esperada, obtenida, mensaje["texto"]))

for categoria, total in totales.most_common():
    print(f"{categoria:<11}{aciertos[categoria]} de {total}")
print(f"{'total':<11}{aciertos.total()} de {len(mensajes)}")
for mensaje_id, esperada, obtenida, texto in fallos[:6]:
    print(f"{mensaje_id:>3} era {esperada} y dice {obtenida}: {texto[:58]}")
