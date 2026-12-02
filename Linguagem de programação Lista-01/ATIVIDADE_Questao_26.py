idade = int(input("digite a idade:"))
if idade < 0:
    print("idade inválida.")
elif idade < 12:
    print("criança.")
elif idade < 18:
    print("adolescente.")
else:
    print("adulto.")