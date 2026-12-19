from buzon.mensajes import Canal, Mensaje

raro = Mensaje(
    mensaje_id="seis", recibido="ayer", canal=Canal.WEB, texto="Hola", urgencia="normal"
)
print(raro)
