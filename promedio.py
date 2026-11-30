def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.

    Parámetros:
        numeros (list): Lista de números enteros o decimales.

    Retorna:
        float: El promedio de los números de la lista.

    Errores:
        ValueError: Si la lista está vacía.

    Ejemplo:
        >>> calcular_promedio([10, 8, 9, 7])
        8.5
    """
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacía.")

    suma = sum(numeros)
    promedio = suma / len(numeros)
    return promedio


# Prueba de la función
notas = [10, 8, 9, 7]
resultado = calcular_promedio(notas)
print("El promedio es:", resultado)
