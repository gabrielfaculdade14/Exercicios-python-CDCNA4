n = int(input("Digite um número inteiro (n >= 0): "))

atual = n
while atual >= 0:
    if atual > 0 and atual % 5 == 0:
        print(f"{atual} é divisível por 5")
    else:
        print(atual)
    atual = atual - 1

# MICRODEFESA: a linha `atual = atual - 1` é o decremento que faz o contador diminuir a cada passo até romper a condição `atual >= 0` e encerrar o loop.
