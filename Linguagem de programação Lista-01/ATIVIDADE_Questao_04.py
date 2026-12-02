import math
print("1 - calcula a hipotenusa:")
print("2 - calcula o cateto:")
opcao = int(input("escolha uma opção: "))
if opcao == 1:
    cateto1 = float(input("digite o valor do cateto 1: "))
    cateto2 = float(input("digite o valor do cateto 2: "))
    hipotenusa = math.sqrt(cateto1 ** 2 + cateto2 ** 2)
    print("o valor da hipotenusa é:", hipotenusa)
elif opcao == 2:
    hipotenusa = float(input("digite o valor da hipotenusa: "))
    cateto1 = float(input("digite o valor do cateto 1: "))
    resultado = math.sqrt(hipotenusa ** 2 - cateto1 ** 2)
    print("o valor do cateto é:", resultado)
else:
    print("opção inválida")    