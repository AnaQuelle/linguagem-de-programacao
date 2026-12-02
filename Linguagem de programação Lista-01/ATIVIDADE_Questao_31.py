ano = int(input("digite o ano:"))
if ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0):
    print("o ano informado é bissexto.")
else:
    print("o ano informado não é bissexto.")