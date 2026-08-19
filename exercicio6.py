limite = int(input("Digite o limite (>= 1): "))
divisor = int(input("Digite o divisor (!= 0): "))

soma = 0
for i in range(1, limite + 1):
    if i % divisor == 0:
        soma = soma + i

print(f"Soma dos múltiplos: {soma}")

# MICRODEFESA: precisa iniciar `soma = 0` pra ter um ponto de partida limpo (elemento neutro da adição) antes de começar a acumular no loop.
