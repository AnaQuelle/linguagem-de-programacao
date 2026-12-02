L1 = float(input("digite o valor do lado 1: "))
L2 = float(input("digite o valor do lado 2: "))
L3 = float(input("digite o valor do lado 3: "))
if L1 + L2 > L3 and L1 + L3 > L2 and L2 + L3 > L1:
    print("os lados informados podem formar um triângulo.")
    if L1 == L2 and L2 == L3:
        print("o triângulo é equilátero.")
    elif L1 == L2 or L1 == L3 or L2 == L3:
        print("o triângulo é escaleno.")
    else:
        print("o triângulo é isósceles.")
else:
    print("os lados informados não podem formar um triângulo.")    