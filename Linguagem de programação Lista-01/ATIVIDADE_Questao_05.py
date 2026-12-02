numero = int(input("digite o último número da placa:"))
if numero % 2 == 0:
    print("o número informado é par.")
    print("o veículo deverá utilizar o portão A.")
else:
    print("o número informado é ímpar.")
    print("o veículo deverá utilizar o portão B.")