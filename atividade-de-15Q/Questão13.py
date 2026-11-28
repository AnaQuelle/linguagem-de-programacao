produtividade = float(input("Nota de produtividade: "))
pontualidade = float(input("Nota de pontualidade: "))
equipe = float(input("Nota de trabalho em equipe: "))
media = (produtividade + pontualidade + equipe) / 3
print("Média:", media)
if media >= 8:
    print("Exelente")
elif media >= 6:
    print("Bom")
else:
    print("Precisa melhorar")