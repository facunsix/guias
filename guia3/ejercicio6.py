# Inicializamos variables para el mejor tiempo
mejor_tiempo = None
vehiculo_mejor = None

# Procesar 12 competidores
for i in range(1, 13):
    print(f"\nCompetidor {i}:")
    num_vehiculo = int(input("Ingrese el número de vehículo: "))
    tiempo = float(input("Ingrese el tiempo en segundos: "))
    
    # Si es el primer competidor o si su tiempo es mejor que el actual
    if mejor_tiempo is None or tiempo < mejor_tiempo:
        mejor_tiempo = tiempo
        vehiculo_mejor = num_vehiculo

# Mostrar resultado
print("\n--- RESULTADO ---")
print(f"El vehículo con el mejor tiempo es el número: {vehiculo_mejor}")
print(f"Mejor tiempo: {mejor_tiempo:.2f} segundos")
