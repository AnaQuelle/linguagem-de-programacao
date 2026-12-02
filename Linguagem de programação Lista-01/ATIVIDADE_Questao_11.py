valor = float(input("digite o valor emprestado:"))
taxa = float(input("digite a taxa de juros mensal (%):"))
meses = int(input("digite a quantidade de meses:"))
taxa = taxa / 100
juros = valor * taxa * meses
montante = valor + juros
print("juros pagos:", juros)
print("montante total a pagar:", montante)