def potencia(base, expoente):
    resultado = 1
    for i in range(expoente):
        resultado = resultado * base
    return resultado

base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente (>= 0): "))

res = potencia(base, expoente)
print(f"Resultado: {res}")

# MICRODEFESA: começar em 1 é o neutro da multiplicação e já trata o caso de expoente 0 direto (qualquer número elevado a 0 dá 1 e o loop nem roda).
