vendedores = []
ventas = []

for i in range(15):
    nombre = input(f"Ingrese el nombre del vendedor {i+1}: ")
    venta_dolares = float(input(f"Ingrese la venta en dólares de {nombre}: "))

    vendedores.append(nombre)
    ventas.append(venta_dolares)

mayor_venta = ventas[0]
menor_venta = ventas[0]
vendedor_mayor = vendedores[0]
vendedor_menor = vendedores[0]

for i in range(1, 15):
    if ventas[i] > mayor_venta:
        mayor_venta = ventas[i]
        vendedor_mayor = vendedores[i]
    if ventas[i] < menor_venta:
        menor_venta = ventas[i]
        vendedor_menor = vendedores[i]

cambio = 140
mayor_pesos = mayor_venta * cambio
menor_pesos = menor_venta * cambio

print("\n--- Resultados ---")
print(f"Mayor venta: {vendedor_mayor} con ${mayor_venta} dólares ({mayor_pesos} pesos).")
print(f"Menor venta: {vendedor_menor} con ${menor_venta} dólares ({menor_pesos} pesos).")
