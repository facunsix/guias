def tipo_triangulo(l1, l2, l3):
    if l1 == l2 == l3:
        return "Equilátero"
    elif l1 != l2 and l2 != l3 and l1 != l3:
        return "Escaleno"
    else:
        return "Isósceles"

# Escenarios de prueba
print("Escenario 1:", tipo_triangulo(10, 15, 20))
print("Escenario 2:", tipo_triangulo(30, 30, 30))
print("Escenario 3:", tipo_triangulo(20, 20, 30))
