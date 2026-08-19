def classificar_numero(numero):
    if numero == 0:
        return "zero"
    elif numero > 0:
        if numero % 2 == 0:
            return "positivo e par"
        else:
            return "positivo e ímpar"
    else:
        if numero % 2 == 0:
            return "negativo e par"
        else:
            return "negativo e ímpar"

n = int(input("Digite um número inteiro: "))
r = classificar_numero(n)
print(r)

# MICRODEFESA: zero é neutro (nem positivo nem negativo), então precisa de uma verificação própria de cara pra não cair nos outros ifs.
