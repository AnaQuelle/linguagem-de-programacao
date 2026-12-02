preço = float(input("digite o preço unitário:"))
quantidade = int(input("digite a quantidade comprada:"))
desconto = float(input("digite o desconto em reais:"))
total = (preço * quantidade) - desconto
print("o valor total a pagar é:", total)