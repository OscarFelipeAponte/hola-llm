tienda = "TiendaAndina"
mensajes_por_dia = 500
print("Hola, soy el asistente de", tienda)
print("Hoy voy a responder", mensajes_por_dia, "mensajes de clientes")
tokens_por_mensaje = 200
tokens_al_dia = (mensajes_por_dia * tokens_por_mensaje)
print("Tokens que gastaré hoy:", tokens_al_dia)
clientes_atendidos = 350
print("Clientes atendidos hoy:", clientes_atendidos)
precio_por_millon = 8
costo_dolares = (tokens_al_dia / 1_000_000) * precio_por_millon
print("Costo diario en dólares:", costo_dolares)
trm = 3309.55
costo_pesos = (costo_dolares * trm)
print('Costo en pesos:',round(costo_pesos))