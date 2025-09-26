# Crear matriz 4x4 con ceros
matriz = [[0 for _ in range(4)] for _ in range(4)]

# Poner 1 en la diagonal principal
for i in range(4):
    matriz[i][i] = 1

# Mostrar la matriz
for fila in matriz:
    for elem in fila:
        print(elem, end=" ")
    print()
