#Escreva um programa que calcule a soma de todos os elementos de uma lista.

lista = [10, 40, 20, 30]
soma = 0
maior = 0
menor = 999
for i in lista:
    soma = soma + i
    if i > maior:
        maior = i
    if i < menor or menor == 0:
        menor = i       
print(f"A soma de todos os elementos da lista é: {soma} ")
print(f"O maior elemento da lista é: {maior} ")
print(f"O menor elemento da lista é: {menor} ")