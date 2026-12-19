from pydantic import BaseModel


class Contacto(BaseModel):
    nombre: str
    telefono: str | None
    pedido_id: str | None = None


print("Obligatorios:", Contacto.model_json_schema()["required"])
