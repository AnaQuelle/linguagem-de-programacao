n1=int(input("Primeira nota "))
n2=int(input("Segunda nota "))
n3=int(input("Terceira nota "))
n4=int(input("Quarta nota "))
soma = n1 + n2 + n3 + n4
media = soma / 4
if media>=7:
    print("Aprovado")
elif media>=5:
    print("Recuperação")
else: media<=4.9
print("Reprovado")