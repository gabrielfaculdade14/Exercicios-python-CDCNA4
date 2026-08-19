n = int(input("Digite um número inteiro: "))

entre = (n >= 10 and n <= 50)
par = (n % 2 == 0)
os_dois = entre and par

print(f"Está no intervalo: {entre}")
print(f"É par: {par}")
print(f"Atende às duas regras: {os_dois}")

# MICRODEFESA: o `and` exige que as duas condições sejam True juntas. Com `or`, um número ímpar tipo 11 retornaria True só por estar no intervalo.
