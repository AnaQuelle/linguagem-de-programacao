medicao1 = float(input("digite a primeira medição:"))
medicao2 = float(input("digite a segunda medição:"))
medicao3 = float(input("digite a terceira medição:"))
medicao4 = float(input("digite a quarta medição:"))
medicao5 = float(input("digite a quinta medição:"))
soma = 0
quantidade = 0
if medicao1 > 0 and medicao1 < 1000:
    soma += medicao1
    quantidade += 1
if medicao2 > 0 and medicao2 < 1000:
    soma += medicao2
    quantidade += 1
if medicao3 > 0 and medicao3 < 1000:
    soma += medicao3
    quantidade += 1
if medicao4 > 0 and medicao4 < 1000:
    soma += medicao4
    quantidade += 1
if medicao5 > 0 and medicao5 < 1000:
    soma += medicao5
    quantidade += 1

if quantidade > 0:
    media = soma / quantidade
    print("média das medições válidas:", media)
else:
    print("não há medições válidas")