n = int(input("Digite um inteiro positivo: "))

soma = 0
t = n
while t > 0:
    digito = t % 10
    soma = soma + digito
    t = t // 10

print(f"Soma dos dígitos: {soma}")

# MICRODEFESA: `% 10` pega o resto (último dígito do número) e `// 10` faz a divisão inteira arrancando fora esse último dígito já usado.
