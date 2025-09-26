N = int(input("Ingrese la cantidad de socios a registrar: "))

# Inicializamos contadores y sumas
conteo = [0, 0, 0, 0, 0]       # tenis, rugby, voley, hockey, futbol
suma_edades = [0, 0, 0, 0, 0]  # suma de edades por deporte

for i in range(N):
    print(f"\nSocio {i+1}:")
    num_socio = int(input("Número de socio: "))
    edad = int(input("Edad: "))
    tipo_deporte = int(input("Tipo de deporte (1=Tenis, 2=Rugby, 3=Voley, 4=Hockey, 5=Futbol): "))
    
    if 1 <= tipo_deporte <= 5:
        index = tipo_deporte - 1
        conteo[index] += 1
        suma_edades[index] += edad
    else:
        print("Deporte inválido, se omite este socio.")

# Mostrar resultados
deportes = ["Tenis", "Rugby", "Voley", "Hockey", "Futbol"]

for i in range(5):
    if conteo[i] > 0:
        promedio = suma_edades[i] / conteo[i]
    else:
        promedio = 0
    print(f"\nDeporte: {deportes[i]}")
    print(f"Cantidad de socios: {conteo[i]}")
    print(f"Promedio de edad: {promedio:.2f}")
