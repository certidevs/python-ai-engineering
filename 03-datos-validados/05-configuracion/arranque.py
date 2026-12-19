from buzon.ajustes import Ajustes

ajustes = Ajustes()
print(ajustes)
print("Límite:", ajustes.limite, "Datos:", ajustes.carpeta_datos)
print("La clave tiene", len(ajustes.clave_api.get_secret_value()), "caracteres")
