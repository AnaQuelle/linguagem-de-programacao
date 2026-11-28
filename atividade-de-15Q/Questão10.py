idade = int(input("Digite a idade do aluno: "))
mensalidade = float(input("Digite o valor da mensalidade: R$ "))
if idade > 60:
    mensalidade = mensalidade * 0.80
print("Valor da mensalidade: R$", mensalidade)