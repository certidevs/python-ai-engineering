import json

aviso = {"texto": "Recógelo mañana", "pedido_id": None, "urgente": True}

print(aviso)
print(json.dumps(aviso))
print(json.dumps(aviso, ensure_ascii=False, indent=2))
