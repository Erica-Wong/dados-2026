#Fazer um algoritmo para que seja lida uma determinada quantidade de números. 
# O usuário deverá ser perguntado se deseja continuar (S/s) caso outro caracter for digitado 
# o programa será finalizado somando o total dos números digitados e exibindo a média.

#quantidade = int(input("Digite a quantidade de numeros que deseja informar: "))
contador = 0
soma = 0

while True:
    numero = int(input("Digite um número: "))
    soma = soma + numero
    contador = contador + 1
    resposta = input("Deseja continuar? (Sim/Nao) ")
    if resposta.lower() != "sim":
        break
media = soma/contador
print(f"A soma dos números digitados é: {soma} e a média é: {media}")