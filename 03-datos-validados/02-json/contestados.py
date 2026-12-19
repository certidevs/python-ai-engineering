import json
from datetime import datetime
from pathlib import Path

REGISTRO = Path("contestados.jsonl")


def apuntar(mensaje_id: int, quien: str) -> None:
    """Añade una línea al registro de mensajes contestados."""
    hora = datetime.now().isoformat(timespec="seconds")
    linea = {"mensaje_id": mensaje_id, "quien": quien, "hora": hora}
    with REGISTRO.open("a", encoding="utf-8") as fichero:
        fichero.write(json.dumps(linea, ensure_ascii=False) + "\n")


apuntar(6, "Lucía")
apuntar(21, "Mario")
