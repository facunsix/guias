
total_personas = 0
total_varones = 0
total_mujeres = 0
varones_en_rango = 0

mayor_edad = -1    
doc_mayor = 0       
sexo_mayor = ""    


documento = int(input("Ingrese número de documento (0 para finalizar): "))

while documento != 0:  
    edad = int(input("Ingrese edad: "))
    sexo = input("Ingrese sexo (M/F): ").upper()

   
    total_personas = total_personas + 1


    if sexo == "M":
        total_varones = total_varones + 1
        if edad >= 16 and edad <= 65:
            varones_en_rango = varones_en_rango + 1

  
    elif sexo == "F":
        total_mujeres = total_mujeres + 1

 
    if edad > mayor_edad:
        mayor_edad = edad
        doc_mayor = documento
        sexo_mayor = sexo

 
    documento = int(input("Ingrese número de documento (0 para finalizar): "))


if total_varones > 0:
    porcentaje = (varones_en_rango * 100) / total_varones
else:
    porcentaje = 0


print("\n--- Resultados del Censo ---")
print("Cantidad total de personas:", total_personas)
print("Cantidad de varones:", total_varones)
print("Cantidad de mujeres:", total_mujeres)
print("Porcentaje de varones entre 16 y 65 años:", porcentaje, "%")
print("Persona de mayor edad -> Documento:", doc_mayor, "Edad:", mayor_edad, "Sexo:", sexo_mayor)
