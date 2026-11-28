consumo = float(input("Digite o consumo de energia em kWh: "))
valor_conta = float(input("Digite o valor da conta: R$ "))
if consumo <= 100:
    valor_final = valor_conta * 0.90
else:
    valor_final = valor_conta
print("Valor final da conta: R$", valor_final)