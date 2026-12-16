def es_palindrom(palabra):
    palabra = palabra.lower()

    if palabra == palabra[::-1]:
        return True
    else:
        return False


print(es_palindrom("radar"))
print(es_palindrom("hola"))
print(es_palindrom("ara"))
print(es_palindrom("civic"))