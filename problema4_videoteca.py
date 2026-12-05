"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 4: Videoteca digital

Se cuenta cuántos títulos del catálogo cumplen, al mismo tiempo,
con una calificación mínima y con un año de lanzamiento mínimo.
"""

# ---------------------------------------------------------------------
# Datos iniciales
# Cada fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
# ---------------------------------------------------------------------
catalogo = [
    ["Ecos del Futuro",     2021, 8, "Ciencia ficción"],
    ["La Casa del Lago",    2012, 9, "Drama"],
    ["Ruta Nocturna",       2018, 6, "Acción"],
    ["Sombras de Cristal",  2023, 8, "Misterio"],
    ["Risas en Cadena",     2015, 7, "Comedia"],
    ["El Último Faro",      2015, 8, "Aventura"],
    ["Códigos Rotos",       2019, 9, "Suspenso"],
    ["Mar de Estrellas",    2010, 5, "Animación"],
]

# Criterios definidos para la búsqueda
CALIFICACION_MINIMA = 8   # umbral de popularidad
ANIO_MINIMO = 2015        # año límite de actualidad

# Posiciones de cada dato dentro de una fila de la matriz
POS_TITULO = 0
POS_ANIO = 1
POS_CALIFICACION = 2
POS_GENERO = 3


def cumple_criterios(titulo, calificacion_minima, anio_minimo):
    """Devuelve True si el título cumple los DOS criterios a la vez."""
    calificacion = titulo[POS_CALIFICACION]
    anio = titulo[POS_ANIO]
    return calificacion >= calificacion_minima and anio >= anio_minimo


def contar_titulos(matriz, calificacion_minima, anio_minimo):
    """
    Recorre la matriz y cuenta los títulos con
    calificación >= calificacion_minima  y  año >= anio_minimo.
    """
    contador = 0
    for titulo in matriz:
        if cumple_criterios(titulo, calificacion_minima, anio_minimo):
            contador = contador + 1
    return contador


def mostrar_titulos_que_cumplen(matriz, calificacion_minima, anio_minimo):
    """Lista los títulos que cumplen los criterios (apoyo para verificar)."""
    for titulo in matriz:
        if cumple_criterios(titulo, calificacion_minima, anio_minimo):
            print(f"  - {titulo[POS_TITULO]} "
                  f"({titulo[POS_ANIO]}, calificación {titulo[POS_CALIFICACION]}, "
                  f"{titulo[POS_GENERO]})")


def main():
    print("=== VIDEOTECA DIGITAL ===")
    print(f"Títulos en el catálogo: {len(catalogo)}")
    print(f"Criterios: calificación >= {CALIFICACION_MINIMA} "
          f"y año de lanzamiento >= {ANIO_MINIMO}")
    print()

    total = contar_titulos(catalogo, CALIFICACION_MINIMA, ANIO_MINIMO)

    print("Títulos que cumplen ambos criterios:")
    mostrar_titulos_que_cumplen(catalogo, CALIFICACION_MINIMA, ANIO_MINIMO)
    print()
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
