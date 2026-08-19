n = int(input("Digite um inteiro positivo: "))

invertido = 0
t = n
while t > 0:
    digito = t % 10
    invertido = (invertido * 10) + digito
    t = t // 10

print(f"Número invertido: {invertido}")

# MICRODEFESA: no tipo `int` do Python, zeros à esquerda não têm valor posicional e são ignorados automaticamente (0021 vira 21).
