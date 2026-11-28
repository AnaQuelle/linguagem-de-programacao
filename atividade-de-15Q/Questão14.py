saldo = float (input("Digite o saldo da conta: R$ "))
saque = float (input("Digite o valor do saque: R$ "))
if saque <= saldo:
    print("Saque autorizado")
else:
    print("Saque insuficiente")