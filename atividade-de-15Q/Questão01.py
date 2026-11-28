valor = float (input("Digite o valor da compra: R$ "))
if valor >= 200:
    valor_final = valor * 0.85
else:
    valor_final = valor
print("Valor final: R$", valor_final)

