from leer_registro import RUTA, leer_uno_a_uno

llamadas = leer_uno_a_uno(RUTA)
print("Llamadas:", sum(1 for llamada in llamadas))
print("Con Opus:", sum(1 for llamada in llamadas if "opus" in llamada["modelo"]))
