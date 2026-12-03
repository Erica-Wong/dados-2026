paises = ["Brasil","Franca","Alemanha","Ira","Chile"]

pais =int(input("Digite o indice do pais que deseja acessar: "))


for pais in paises:
    if pais.lower() == paises.lower():
        print("Pais encontrado!")
        break
else:
    print("Pais não encontrado!")