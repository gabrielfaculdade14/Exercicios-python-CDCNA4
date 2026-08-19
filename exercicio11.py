def calcular(a, b, operacao):
    if operacao == "+":
        return a + b
    elif operacao == "-":
        return a - b
    elif operacao == "*":
        return a * b
    elif operacao == "/":
        if b == 0:
            return None
        return a / b
    else:
        return None

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
operacao = input("Digite a operação (+, -, *, /): ")

resultado = calcular(n1, n2, operacao)

if resultado is None:
    print("Operação inválida")
else:
    print(f"Resultado: {resultado}")

# MICRODEFESA: `print` só cospe texto no terminal. O `return` devolve o valor pra quem chamou a função poder tratar se foi `None` ou usar o resultado em outra lógica.
