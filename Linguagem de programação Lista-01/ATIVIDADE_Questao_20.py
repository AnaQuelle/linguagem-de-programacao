nome = input("digite o nome:")
ano_nascimento = int(input("digite o ano de nascimento:"))
ano_atual = 2026
idade = ano_atual - ano_nascimento
if idade >= 18:
    situacao = "Pode entrar desacompanhado."
else:
    situacao = "Precisa estar acompanhado por um adulto."
print("Nome:", nome)
print("Idade:", idade)
print("Situação:", situacao)