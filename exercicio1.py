n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
n3 = float(input("Digite a terceira nota: "))

media = (n1 + n2 + n3) / 3

if media < 4.0:
    classificacao = "Reprovado"
elif media < 6.0:
    classificacao = "Recuperação"
elif media < 9.0:
    classificacao = "Aprovado"
else:
    classificacao = "Aprovado com destaque"

print(f"Média: {media:.2f}")
print(f"Classificação: {classificacao}")

# MICRODEFESA: se testar as faixas na ordem errada, uma nota tipo 9.5 pode cair num if anterior e ser classificada errado. A ordem garante a filtragem correta.
