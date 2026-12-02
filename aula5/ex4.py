# Peça ao usuário para digitar uma string e 
# verifique se ela é um palíndromo (lê-se igual de trás para frente) usando for.

texto = input("Digite uma string: ")
texto_invertido = ""
for i in range(len(texto) - 1, -1, -1):
    texto_invertido += texto[i]
if texto == texto_invertido:
    print("A string é um palíndromo.")
else:
    print("A string não é um palíndromo.")