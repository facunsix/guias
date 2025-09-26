
cantidad_productos = int(input("Ingrese la cantidad de productos que desea comprar: "))  # int
costo_envio = 0 
mensaje = ""   


if cantidad_productos < 5:
    mensaje = "No se permiten compras inferiores a 5 productos."
elif 5 <= cantidad_productos <= 15:
    costo_envio = 200
    mensaje = f"El costo de envío es de ${costo_envio}."
else:
    mensaje = "El envío es gratuito."


print(mensaje)
