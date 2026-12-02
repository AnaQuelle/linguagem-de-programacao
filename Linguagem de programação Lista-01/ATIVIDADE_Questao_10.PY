capital = float(input("digite o valor financiado:"))
taxa = float(input("digite a taxa de juros mensal (%):"))
meses = int(input("digite a quantidade de meses:"))
taxa = taxa / 100
juros = capital * taxa * meses
montante = capital + juros
print("juros acumulados:", juros)
print("montante total a pagar:", montante)