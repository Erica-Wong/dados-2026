numero = int(input("Digite um numero: "))
quantidade = int(input("Digite a quantidade de vezes que deseja multiplicar: "))

for numero in range(1, quantidade + 1):
    print(f"{numero} + {numero} = {numero + numero} e media = {(numero + numero) / quantidade}")