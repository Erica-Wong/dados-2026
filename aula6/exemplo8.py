paises = ["Brasil","Franca","Alemanha","Ira","Chile"]

pais =input("Digite o indice do pais que deseja acessar: ")


for i in paises:
    if pais.lower() == i.lower():
        print("Pais encontrado!")
        break
else:
    print("Pais não encontrado!")

