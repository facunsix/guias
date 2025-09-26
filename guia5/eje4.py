import random

# Crear matriz CANT de 50 artículos x 15 vendedores (ventas simuladas aleatorias)
CANT = [[random.randint(0, 20) for _ in range(15)] for _ in range(50)]

# Vector TOTAL de 15 vendedores (inicializado en 0)
TOTAL = [0] * 15

# Calcular el total vendido por cada vendedor (sumar por columnas)
for j in range(15):
    for i in range(50):
        TOTAL[j] += CANT[i][j]

# Mostrar el total vendido por cada vendedor
for j in range(15):
    print(f"Vendedor {j+1}: Total vendido = {TOTAL[j]}")

# Determinar el vendedor con mayor venta
mayor_venta = max(TOTAL)
vendedor_top = TOTAL.index(mayor_venta) + 1

print("\nEl vendedor con mayor venta fue el número", vendedor_top, "con un total de", mayor_venta, "artículos.")
