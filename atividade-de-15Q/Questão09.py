distancia = float(input("Digite a distância da entrega (km): "))
if distancia <= 5:
    valor_frete = 5.00
elif distancia <= 10:
    valor_frete = 10.00
else:
    valor_frete = 15.00
print("Valor do frete: R$", valor_frete)