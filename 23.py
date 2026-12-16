def crear_repetits(repeticions, caracter):
    # Prec: Passar dos valors, número de repeticions i el caràcter
    # Post: Retorna el caràcter repetit el número de repeticions
    return caracter * repeticions


# Programa principal
a = int(input("Introdueix un número: "))
c = input("Introdueix un caràcter: ")

print(crear_repetits(a, c))