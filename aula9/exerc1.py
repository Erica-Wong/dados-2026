# Analise a tupla
#numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
#Faça um programa que informe:
#Quantidade de elementos:
#Maior número:
#Menor número:
#Soma:
#Média:
#Quantidade de pares:
#Quantidade de ímpares:
#Quantidade de números maiores que 20:
#Quantidade de números menores que 10:

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

# Análise da tupla

print("Quantidade de elementos:", len(numeros))
print("Maior número:", max(numeros))
print("Menor número:", min(numeros))
print("Soma:", sum(numeros))
print("Média:", sum(numeros) / len(numeros))

# Quantidade de pares e ímpares
pares = 0
impares = 0

for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)

# Números maiores que 20
maiores_20 = 0
for numero in numeros:
    if numero > 20:
        maiores_20 += 1

print("Números maiores que 20:", maiores_20)