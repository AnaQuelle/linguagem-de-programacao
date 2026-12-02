nota = float(input("digite a nota final:"))
if nota < 0 or nota > 10:
    print("nota inválida.")
elif nota >= 7:
    print("aprovado.")
elif nota >= 5:
    print("recuperação.")    
else:
    print("reprovado.")