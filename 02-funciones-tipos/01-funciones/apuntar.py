def apuntar(mensaje_id, lista=None):
    """Añade un mensaje a una lista de tareas y la devuelve."""
    if lista is None:
        lista = []
    lista.append(mensaje_id)
    return lista


lucia = apuntar(6)
mario = apuntar(21)
print("Lucía:", lucia)
print("Mario:", mario)
