from buzon.formulario import leer_envios

envios, rechazados = leer_envios("datos/formulario.jsonl")
print(len(envios), "aceptados,", len(rechazados), "rechazados")
for motivo in rechazados:
    print(motivo)
