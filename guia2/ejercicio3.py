
precio1 = float(input("Ingrese el precio por Kg del producto 1: "))
cantidad1 = float(input("Ingrese la cantidad en Kg del producto 1: "))

precio2 = float(input("Ingrese el precio por Kg del producto 2: "))
cantidad2 = float(input("Ingrese la cantidad en Kg del producto 2: "))

precio3 = float(input("Ingrese el precio por Kg del producto 3: "))
cantidad3 = float(input("Ingrese la cantidad en Kg del producto 3: "))


monto1 = precio1 * cantidad1
monto2 = precio2 * cantidad2
monto3 = precio3 * cantidad3


print(f"El monto del producto 1 es: ${monto1:.2f}")
print(f"El monto del producto 2 es: ${monto2:.2f}")
print(f"El monto del producto 3 es: ${monto3:.2f}")


total = monto1 + monto2 + monto3
print(f"El total de la compra es: ${total:.2f}")


if total > 100:
    nuevo_total = total * 0.90  
    print(f"Se aplicó un 10% de descuento. El nuevo total es: ${nuevo_total:.2f}")
else:
    print("No se aplica descuento.")
