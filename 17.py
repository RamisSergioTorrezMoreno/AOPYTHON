def longitud(elemento):
    contador = 0

    for i in elemento:
        contador += 1

    return contador


print(longitud("Hola"))
print(longitud([1, 2, 3, 4, 5]))