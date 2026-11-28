nome = input("Digite o nome do aluno: ")
matricula = input("Digite o número da matrícula do aluno: ")
matriculado =  input("Está regulamente matriculado? (Sim/Não): ")
refeição = input("Já utilizou a refeição neste turno? (Sim/Não): ")
if matriculado.lower() == "sim" and refeição.lower() == "não":
    print("Refeição liberada")
else:
    print("Refeição não liberada")
        