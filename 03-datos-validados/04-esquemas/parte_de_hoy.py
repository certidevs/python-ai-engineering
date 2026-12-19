from pydantic import ValidationError

from buzon.parte import Parte

texto = """
{"fecha": "2026-01-02", "fichas": [
  {"mensaje_id": 1, "categoria": "devolucion", "urgente": false, "pedido_id": "56128"},
  {"mensaje_id": 4, "categoria": "botas", "urgente": false}
]}
"""
try:
    Parte.model_validate_json(texto)
except ValidationError as error:
    for fallo in error.errors():
        print(fallo["loc"])
        print(fallo["msg"])
