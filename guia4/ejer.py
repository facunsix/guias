
n = int(input("Ingrese la cantidad de notas: "))

notas = []
for i in range(n):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    notas.append(nota)

nota_maxima = notas[0] 
suma = 0

for i in range(n):
    if notas[i] > nota_maxima:
        nota_maxima = notas[i] 
    suma += notas[i] 


promedio = suma / n

print(f"La nota más alta es: {nota_maxima}")
print(f"El promedio de las notas es: {promedio:.2f}")
