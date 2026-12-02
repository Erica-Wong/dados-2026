nomes =["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome que deseja procurar: ")

for nome in nomes:
    if procurar.lower() == nome.lower():
        print("Nome encontrado!")
        break
else:
    print("Nome não encontrado!")