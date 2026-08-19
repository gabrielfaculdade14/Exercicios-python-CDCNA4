n = int(input("Digite um número inteiro (n > 1): "))

divisores = 0
for i in range(1, n + 1):
    if n % i == 0:
        divisores = divisores + 1

if divisores == 2:
    print("É primo")
else:
    print("Não é primo")

# MICRODEFESA: por definição, primo só é divisível por 1 e por ele mesmo. Contando de 1 até n, um primo precisa ter exatamente 2 divisores.
