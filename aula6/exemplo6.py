frutas = ["morango", "tangerina", "abacaxi", "uva"]

# for tradicional
for i in range(len(frutas)):
    print(i,frutas[i])  # acessando cada elemento da lista usando um loop for

# usando o enumerate
for indice, fruta in enumerate(frutas):
    print(indice, fruta)  # acessando cada elemento da lista usando enumerate