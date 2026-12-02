x = float(input("digite o valor de x:"))
y = float(input("digite o valor de y:"))
if x > 0 and y > 0:
    print("o ponto está no primeiro quadrante.")
elif x < 0 and y > 0:
    print("o ponto está no segundo quadrante.")
elif x < 0 and y < 0:
    print("o ponto está no terceiro quadrante.")
elif x > 0 and y < 0:
    print("o ponto está no quarto quadrante.")
else:
    print("o ponto está sobre um dos eixos.")