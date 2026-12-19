import json

from buzon.formulario import Envio

esquema = Envio.model_json_schema()
print("Campos:", list(esquema["properties"]))
print("Obligatorios:", esquema["required"])
print(json.dumps(esquema["properties"]["texto"]))
print(json.dumps(esquema["properties"]["valoracion"], indent=2))
