nome = str(input("Digite o nome: "))
idade = int(input("Digite a idade: "))
condicao = input("Digite a condição (deficiente/normal/gestante): ")
if idade >= 65 and condicao == "normal":
    print(f"O usuario nome tem prioridade por idade.")
if condicao == "deficiente" or condicao == "gestante":
    print(f"O usuario", nome, "tem prioridade por condicao.")
if idade < 65 and condicao == "normal":
    print(f"O usuario", nome, "não tem prioridade.")