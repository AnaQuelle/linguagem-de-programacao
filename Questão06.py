idade = int(input("Digite sua idade: "))
matriculado = input("Está matriculado em curso superior? (Sim/Não): ")
if idade >= 18 and idade <= 25 and matriculado.lower() == "sim":
    print("Candidato apto para seleção")
else:
    print("Candidato não apto")