frutas = ["morango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja")  # adicionando uma nova fruta à lista ao final da lista
frutas.insert(0,"kiwi")  # adicionando uma nova fruta no inicio da lista
frutas.remove("uva")  # removendo a fruta "uva" da lista
frutas.pop()  # removendo o ultimo elemento da lista
del frutas[0]  # removendo o primeiro elemento da lista
print(frutas)  # imprimindo a lista atualizada com a nova fruta

