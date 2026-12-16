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