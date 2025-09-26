for i in range(1, 6):
    print(f"\nCliente {i}:")

    dni = int(input("Ingrese el DNI del cliente: "))
    tipo_servicio = int(input("Ingrese el tipo de servicio 1=30MB, 2=50MB, 3=100MB: "))

    if tipo_servicio == 1:
        monto = 750
    elif tipo_servicio == 2:
        monto = 1100
    elif tipo_servicio == 3:
        monto = 1500 * 0.95 
    else:
        print("Tipo de servicio inválido. Se salta este cliente.\n")
        continue 
    print("------ FACTURA ------")
    print(f"DNI: {dni}")
    print(f"Número de servicio: {tipo_servicio}")
    print(f"Monto a pagar: ${monto:.2f}")
