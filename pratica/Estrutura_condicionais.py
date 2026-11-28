#Definição do programa:
#Cálculo da idade no ano de 2026 e verificação da situação de votção.
#Entrada de dados:
nome = input("Digite seu nome: ")
ano_nascimento = int(input("Digite seu ano de nascimento: "))

#Processamento
idade = 2026 - ano_nascimento

#Tomada de decisão
if idade >= 16:
    situacao= "pode votar"
else:
    situacao= "não pode votar"
    #Saida de dados
print(f"{nome}, em 2026 você terá {idade} anos. Situação: {situacao}.")