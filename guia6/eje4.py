def es_bisiesto(anio):
    if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
        return f"{anio} es bisiesto"
    else:
        return f"{anio} no es bisiesto"

# Escenarios de prueba
print("Escenario 1:", es_bisiesto(2000))   # Podrías elegir cualquiera de los bisiestos
print("Escenario 2:", es_bisiesto(1900))   # Podrías elegir cualquiera de los no bisiestos
