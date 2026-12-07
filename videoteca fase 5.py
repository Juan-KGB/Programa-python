# Autor: Juan Jose Buitrago Rodriguez
# Curso: Fundamentos de Programación
# Descripción: Solución Problema 4 Fase 5 - Videoteca digital (Contar títulos según criterios de calificación y año de lanzamiento)
# Matriz del catálogo de películas

catalogo = [
    ["Interstellar", 2014, 9.0, "Ciencia ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Dune", 2021, 8.2, "Ciencia ficción"],
    ["El Joker", 2019, 8.4, "Drama"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["Batman", 2022, 8.0, "Acción"]
]

# Función para contar los títulos
def contar_titulos(catalogo, umbral, anio_limite):
    contador = 0

    for pelicula in catalogo:
        if pelicula[2] >= umbral and pelicula[1] >= anio_limite:
            contador += 1

    return contador

# Solicitar los criterios al usuario
print("===== VIDEOTECA DIGITAL =====")

umbral = float(input("Ingrese la calificación mínima: "))
anio_limite = int(input("Ingrese el año mínimo de lanzamiento: "))

# Llamar a la función
resultado = contar_titulos(catalogo, umbral, anio_limite)

# Mostrar el resultado
print("Total de titulos que cumplen ambos criterios:", resultado)