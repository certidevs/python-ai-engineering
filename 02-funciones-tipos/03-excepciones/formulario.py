import json


def leer_formulario(ruta: str) -> tuple[list[dict], list[str]]:
    """Devuelve los envíos que se pueden leer y el motivo de los que no."""
    envios, rechazados = [], []
    with open(ruta, encoding="utf-8") as fichero:
        for numero, linea in enumerate(fichero, start=1):
            try:
                envio = json.loads(linea)
            except json.JSONDecodeError as error:
                rechazados.append(f"Línea {numero}: {error}")
            else:
                envios.append(envio)
    return envios, rechazados


envios, rechazados = leer_formulario("datos/formulario.jsonl")
print(len(envios), "leídos,", len(rechazados), "rechazado")
print(rechazados[0])
