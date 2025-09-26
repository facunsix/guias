def esta_aprobado(n1, n2, n3):
    promedio = (n1 + n2 + n3) / 3
    if n1 > 4 and n2 > 4 and n3 > 4 and promedio >= 7:
        return f"Aprobado con promedio {promedio:.2f}"
    else:
        return f"No aprobado con promedio {promedio:.2f}"

# Escenarios de prueba
print("Escenario 1:", esta_aprobado(3, 9, 9))
print("Escenario 2:", esta_aprobado(6, 8, 10))
