def ordenar(a, b):
    if a < b:
        return a, b
    else:
        return b, a

# Escenarios de prueba
print("Escenario 1:", ordenar(5, 9))
print("Escenario 2:", ordenar(8, 3))
