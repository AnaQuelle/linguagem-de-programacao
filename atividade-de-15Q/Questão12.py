consumo = float(input("Digite o consumo de água (m³): "))
if consumo <= 10:
    conta = 30
else:
    conta = 30 + (consumo - 10) * 2
print("Valor da conta de água: R$", conta)    