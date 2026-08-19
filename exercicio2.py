ano = int(input("Digite o ano: "))

if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
    print("Bissexto")
else:
    print("Não bissexto")

# MICRODEFESA: só `% 4 == 0` falha em 1900 porque ele é divisível por 4 e por 100, mas não por 400 (exceção dos anos seculares).
