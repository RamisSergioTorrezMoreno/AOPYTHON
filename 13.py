num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))

print("Suma:", num1 + num2)
print("Resta:", num1 - num2)
print("Multiplicación:", num1 * num2)

if num2 != 0:
    print("División:", num1 / num2)
    print("División entera:", num1 // num2)
    print("Módulo:", num1 % num2)
else:
    print("No se puede dividir entre cero")

print("Potencia:", num1 ** num2)
numero = int(input("Introduce un número entero: "))

print("Binario:", bin(numero))
print("Octal:", oct(numero))
print("Decimal:", numero)
print("Hexadecimal:", hex(numero))
def gran(a, b):
    if a > b:
        return a
    else:
        return b
print(gran(5, 8))
print(gran(10, 3))
print(gran(7, 7))
def gran_de_tres(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


print(gran_de_tres(5, 8, 3))
print(gran_de_tres(10, 4, 7))
print(gran_de_tres(2, 6, 9))
def longitud(elemento):
    contador = 0

    for i in elemento:
        contador += 1

    return contador


print(longitud("Hola"))
print(longitud([1, 2, 3, 4, 5]))
def longitud(elemento):
    contador = 0

    for i in elemento:
        contador += 1

    return contador


print(longitud("Hola"))
print(longitud([1, 2, 3, 4, 5]))
def es_vocal(caracter):
    if caracter.lower() in "aeiou":
        return True
    else:
        return False


print(es_vocal("a"))
print(es_vocal("b"))
print(es_vocal("E"))