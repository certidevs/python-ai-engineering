from formulario import envios

notas = []
for envio in envios:
    try:
        notas.append(int(envio["valoracion"]))
    except TypeError:
        pass

print(len(notas), "valoraciones")
