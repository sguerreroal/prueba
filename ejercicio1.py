peli = input("ingrese el nombre de las pelicula: ")
duracion = float(input("ingrese la duracion de la pelicula en minutos: "))
if duracion < 30:
    print(peli,",cortometraje")
elif duracion <= 59:
    print(peli,",pelicula corta")
elif duracion <= 119:
    print(peli,",pelicula estandar")
elif duracion <= 150:
    print(peli,",PRO")
elif duracion <= 160:
    print(peli,",PROMAX")    
elif duracion <= 179:
    print(peli,",pelicula larga")
else:
    print(peli,",pelicula epica")
