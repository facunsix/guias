
edades = []

for i in range(20):
    edad = int(input(f"Ingrese la edad de la persona {i+1}: "))
    edades.append(edad)


suma_edades = 0
for i in range(20):
    suma_edades = suma_edades + edades[i]

promedio = suma_edades / 20

menor_edad = edades[0]  
for i in range(1, 20):
    if edades[i] < menor_edad:
        menor_edad = edades[i]

print("\n--- Resultados ---")
print("Promedio de edad:", promedio)
print("Edad de la persona más joven:", menor_edad)
