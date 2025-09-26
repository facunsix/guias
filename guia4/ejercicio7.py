n = 2

patentes = []
choferes = []
tipos_carga = []
horas_egreso = []


contador_te = 0


for i in range(n):
    print(f"\n--- Camión {i+1} ---")
    patente = input("Ingrese la patente del camión: ")
    chofer = input("Ingrese nombre y apellido del chofer: ")
    
  
    while True:
        carga = input("Ingrese el tipo de carga (madera, yerba o té): ").lower()
        if carga in ["madera", "yerba", "té"]:
            break
        print("Carga inválida. Ingrese madera, yerba o té.")
    
    hora = input("Ingrese la hora de egreso (hh:mm): ")

    patentes.append(patente)
    choferes.append(chofer)
    tipos_carga.append(carga)
    horas_egreso.append(hora)


    if carga == "té":
        contador_te += 1


print("\n--- Datos de los camiones ---")
for i in range(n):
    print(f"\nCamión {i+1}:")
    print(f"  Patente: {patentes[i]}")
    print(f"  Chofer: {choferes[i]}")
    print(f"  Carga: {tipos_carga[i]}")
    print(f"  Hora de egreso: {horas_egreso[i]}")

print(f"\nCantidad de camiones que transportan té: {contador_te}")
