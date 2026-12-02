# Leia a idade de uma determinada quantidade de pessoas que também 
# deverá ser informada pelo usuário e diga no final quantos são de maior e menor idade.

quantidade = int(input("Quantas pessoas deseja cadastrar? "))

maiores = 0
menores = 0

for i in range(quantidade):
    idade = int(input(f"Digite a idade da pessoa {i + 1}: "))

    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print("\nResultado:")
print(f"Quantidade de maiores de idade: {maiores}")
print(f"Quantidade de menores de idade: {menores}")

