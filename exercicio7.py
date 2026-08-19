n = int(input("Digite um inteiro (n >= 0): "))

fatorial = 1
for i in range(1, n + 1):
    fatorial = fatorial * i

print(f"{n}! = {fatorial}")

# MICRODEFESA: na multiplicação o elemento neutro é 1. Se começasse em 0, qualquer valor multiplicado por 0 zeraria todo o cálculo.
