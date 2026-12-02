valor1 = float(input("digite o primeiro valor:"))
valor2 = float(input("digite o segundo valor:"))
operacao = input("digite a operação desejada (+, -, *, /):")
if operacao == "+":
    resultado = valor1 + valor2
    print("resultado da soma:", resultado)
elif operacao == "-":
    resultado = valor1 - valor2
    print("resultado da subtração:", resultado)
elif operacao == "*":
    resultado = valor1 * valor2
    print("resultado da multiplicação:", resultado)
elif operacao == "/":
    resultado = valor1 / valor2
    print("resultado da divisão:", resultado)
else:
    print("operação inválida")    