
sueldos = []

for i in range(10):
    sueldo = float(input(f"Ingrese el sueldo del empleado {i+1}: "))
    sueldos.append(sueldo)


print("\n--- Sueldos de los empleados ---")
for i in range(10):
    print(f"Empleado {i+1}: ${sueldos[i]}")


mayor_sueldo = sueldos[0]  
for i in range(1, 10):
    if sueldos[i] > mayor_sueldo:
        mayor_sueldo = sueldos[i]

print("\nEl mayor sueldo es: $", mayor_sueldo)
