def turnos(nombres):
    """Entrega el nombre de quien contesta el siguiente mensaje."""
    for nombre in nombres:
        print("  (preparo el turno de", nombre + ")")
        yield nombre


for nombre in turnos(["Lucía", "Mario", "Ana"]):
    print("Le toca a", nombre)
    if nombre == "Mario":
        break
