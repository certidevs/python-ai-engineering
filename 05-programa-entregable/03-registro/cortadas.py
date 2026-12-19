import json
from collections import Counter

with open("datos/registro_2025.jsonl", encoding="utf-8") as fichero:
    llamadas = [json.loads(linea) for linea in fichero]

cortadas = [llamada for llamada in llamadas if llamada["parada"] != "end_turn"]
print(len(cortadas), "cortadas de", len(llamadas))
for llamada in cortadas:
    print(llamada["hora"], llamada["tarea"], llamada["parada"], llamada["salida"], "tokens")

por_hora = Counter(llamada["hora"][11:13] for llamada in llamadas)
print("Las tres horas con más llamadas:", por_hora.most_common(3))
