n1 = int(input("Digite o primeiro número (n1): "))
n2 = int(input("Digite o segundo número (n2): "))
n3 = int(input("Digite o tern3eiro número (n3): "))

if n1 == n2 and n2 == n3:
    print("Todos iguais")
else:
    maior = n1
    if n2 > maior:
        maior = n2
    if n3 > maior:
        maior = n3
        
    menor = n1
    if n2 < menor:
        menor = n2
    if n3 < menor:
        menor = n3
        
    print(f"Maior: {maior}")
    print(f"Menor: {menor}")

# MICRODEFESA: se houver empate parcial (tipo 9, 9, 4), `n1 > n2` dá False (9 não é maior que 9). Testando acumulação no `maior/menor`, cobrimos empates sem quebrar a lógica.
