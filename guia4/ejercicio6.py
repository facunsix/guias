
n = int(input("Ingrese la cantidad de productos: "))

cantidades = []
costos = []

for i in range(n):
    cantidad = int(input(f"Ingrese la cantidad del producto {i+1}: "))
    costo = float(input(f"Ingrese el costo unitario del producto {i+1}: "))
    cantidades.append(cantidad)
    costos.append(costo)

print("\n--- Totales por producto ---")
for i in range(n):
    total = cantidades[i] * costos[i]
    print(f"Producto {i+1}: Total = ${total:.2f}")
    
    if total > 1000:
        print(f" Este producto supera los $1000")
