total_aulas = int(input("Digite o total de aulas: "))
faltas = int(input("Digite o total de faltas: "))
frequencia = (total_aulas - faltas) / total_aulas * 100
print("Frequência:", frequencia, "%")
if frequencia >= 75:
    print(" Aluno aprovado")
else:
    print(" Aluno reprovado por falta")