estoque = int(input("Digite a quantidade em estoque: "))
if estoque == 0:
    print("Produto esgotado")
elif estoque < 10:
    print("Estoque baixo")
else:
    print("Estoque normal")    