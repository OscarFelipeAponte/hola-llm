pedido = {
    "numero_pedido": 1045,
    "cliente": "Laura Gómez",
    "producto": "Tenis deportivos",
    "precio": 189900,
    "talla": 38,
    "pagado": True
}

print("Cliente:", pedido["cliente"])
print("Producto:", pedido["producto"])
print("Precio:", pedido["precio"])
print("talla:", pedido["talla"])
print("Pagado:", pedido["pagado"])

pedido_2 = {
    "numero_pedido": 1046,
    "cliente": "Carlos Ruiz",
    "producto": "Botas de cuero",
    "precio": 259900,
    "talla": 42,
    "pagado": False,
}

print("Cliente:", pedido_2["cliente"])
print("Producto:", pedido_2["producto"])
print("Pagado:", pedido_2["pagado"])