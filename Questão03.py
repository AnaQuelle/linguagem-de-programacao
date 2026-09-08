idade = int(input("Digite a idade: "))
renda = float(input("Digite a renda mensal: R$ "))
if idade >= 18 and renda >= 2000:
    print("Financiamento aprovado")
else:
    print("Financiamento negado")