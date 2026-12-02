horas = float(input("digite a quantidade de horas de estudo:"))
if horas < 10:
    print("você estudou pouco.")
elif horas <= 40:
    print("você estudou muito.")
else:
    print("plano configurado com", horas, "horas de estudo.")