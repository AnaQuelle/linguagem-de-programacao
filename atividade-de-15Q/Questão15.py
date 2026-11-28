distancia = float(input("Digite a distância da corrida (km): "))
taxa_fixa = 5.00
valor_por_km = distancia * 2.00
total = taxa_fixa + valor_por_km
if distancia > 20:
    total = total * 0.90
print("Valor total da corrida: R$", total)