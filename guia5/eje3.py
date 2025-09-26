# Definir las notas directamente en la matriz (cada fila = un alumno, cada columna = una nota)
matriz_notas = [
    [7, 8, 6, 9, 10],  # Alumno 1
    [5, 6, 4, 7, 8],   # Alumno 2
    [9, 9, 8, 10, 7]   # Alumno 3
    # ... así hasta 40 alumnos
]

# Calcular e imprimir el promedio de cada alumno
for i in range(len(matriz_notas)):
    promedio = sum(matriz_notas[i]) / len(matriz_notas[i])
    print(f"Alumno {i+1}: Promedio = {promedio:.2f}")
