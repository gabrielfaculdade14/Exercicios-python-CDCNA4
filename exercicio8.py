inicio = int(input("Digite o início: "))
passo = int(input("Digite o passo: "))
quantidade = int(input("Digite a quantidade: "))

valor_atual = inicio
for i in range(quantidade):
    if i == quantidade - 1:
        print(valor_atual)
    else:
        print(valor_atual, end=", ")
    valor_atual = valor_atual + passo

# MICRODEFESA: `quantidade` define quantas vezes o loop vai rodar (número de elementos gerados), e não até qual valor numérico a sequência deve parar.
