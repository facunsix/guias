alumnos = 4
notas = [[0]*4 for _ in range(alumnos)]

for i in range(alumnos):
    for j in range(3):
        notas[i][j] = float(input(f"Ingrese nota {j+1} del alumno {i+1}: "))
    notas[i][3] = sum(notas[i][:3]) / 3

for fila in notas:
    print(fila)
