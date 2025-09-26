
n = int(input("Ingrese la cantidad de notas: "))


notas = []


aprobados = 0
desaprobados = 0

for i in range(n):
    nota = int(input(f"Ingrese la nota {i+1}: "))
    notas.append(nota) 
    

    if nota >= 6:
        aprobados = aprobados + 1
    else:
        desaprobados = desaprobados + 1


print("\n--- Resultados ---")
print("Notas cargadas:", notas)
print("Cantidad de aprobados:", aprobados)
print("Cantidad de desaprobados:", desaprobados)
