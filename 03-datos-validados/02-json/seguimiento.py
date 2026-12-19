import json
from pathlib import Path

envio = json.loads(Path(__file__).with_name("envio.json").read_text(encoding="utf-8"))

print("Nivel 1:", type(envio), list(envio))
print("Entrega prevista:", envio["entrega_prevista"])
print("Nivel 2:", type(envio["bultos"]), len(envio["bultos"]))

bulto = envio["bultos"][0]
print("Firma:", bulto["firma"], "Peso:", bulto["peso_kg"])

ultimo = bulto["movimientos"][-1]
print("Nivel 3:", ultimo["lugar"], "-", ultimo["texto"])
