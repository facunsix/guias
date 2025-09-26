def comparar_hermanos(edad1, edad2):
    if edad1 > edad2:
        return f"El hermano 1 es mayor por {edad1 - edad2} años."
    elif edad2 > edad1:
        return f"El hermano 2 es mayor por {edad2 - edad1} años."
    else:
        return "Ambos hermanos tienen la misma edad."

# Escenarios de prueba
print("Escenario 1:", comparar_hermanos(25, 29))
print("Escenario 2:", comparar_hermanos(23, 18))
print("Escenario 3:", comparar_hermanos(20, 20))
