def hora(fecha: str) -> str:
    """Devuelve la hora de una fecha escrita como 2026-01-02 08:12."""
    return fecha[11:]


print("Con un texto:", hora("2026-01-02 08:12"))
print("Con una lista:", hora(["2026-01-02", "08:12"]))
