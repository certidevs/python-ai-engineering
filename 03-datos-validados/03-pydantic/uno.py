from pathlib import Path

from buzon.formulario import Envio

lineas = Path("datos/formulario.jsonl").read_text(encoding="utf-8").splitlines()

bueno = Envio.model_validate_json(lineas[0])
print(bueno.nombre, bueno.valoracion)
print(repr(bueno.recibido))

