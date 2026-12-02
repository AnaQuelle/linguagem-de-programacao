import math
a = float(input("digite o valor de a:"))
b = float(input("digite o valor de b:"))
c = float(input("digite o valor de c:"))
delta = b ** 2 - 4 * a * c
print("o valor de delta é:", delta)
if delta < 0:
    print("não existem raízes reais.")
elif delta == 0:
    x = -b / (2 * a)
    print("existe uma raiz real:", x)
else:
    x1 = (-b + math.sqrt(delta)) / (2 * a)
    x2 = (-b - math.sqrt(delta)) / (2 * a)
    print("primeira raiz real:", x1)
    print("segunda raiz real:", x2)