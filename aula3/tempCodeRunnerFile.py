ome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))
condicao = input("Digite a condição (deficiente/normal/gestante): ")
if idade >= 65 and condicao == "normal":
    print("O usuario", nome, "tem prioridade por idade.")
if condicao == "deficiente" or condicao == "gestante":
    print("O usuario", nome, "tem prioridade por condicao.")
if idade < 65 and condicao == "normal":
    print("O usuario", nome, "não tem prioridade.")