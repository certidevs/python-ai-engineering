"""Qué mensajes corren prisa y en qué orden se contestan."""


def es_urgente(mensaje: dict[str, str]) -> bool:
    """Dice si un mensaje corre prisa."""
    return mensaje["urgencia"] == "alta"


def ordenar(mensajes: list[dict[str, str]]) -> list[dict[str, str]]:
    """Pone los urgentes delante y, dentro de cada grupo, los ordena por hora."""
    return sorted(mensajes, key=lambda mensaje: (not es_urgente(mensaje), mensaje["fecha"]))
