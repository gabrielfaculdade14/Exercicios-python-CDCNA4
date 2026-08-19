def p(numero):
    original = numero
    t = numero
    invertido = 0
    while t > 0:
        digito = t % 10
        invertido = (invertido * 10) + digito
        t = t // 10
    return invertido == original

n = int(input("Digite um número inteiro positivo: "))

if p(n):
    print("Palíndromo")
else:
    print("Não palíndromo")

# MICRODEFESA: precisa salvar o valor em `original` porque a lógica de inversão desestrutura e zera a variável no while. Sem essa cópia, não dá pra comparar depois.
