def sumar_llista(lista):
    suma = 0

    for numero in lista:
        suma += numero

    return suma


def multiplicar_llista(lista):
    resultado = 1

    for numero in lista:
        resultado *= numero

    return resultado


print(sumar_llista([1, 2, 3, 4]))
print(multiplicar_llista([1, 2, 3, 4]))