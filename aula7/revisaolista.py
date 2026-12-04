paises = [ "Brasil", "Estados Unidos", "China", "Chile", "Bolivia"]
pais = input("Insira o país que sera removido da lista: ")

if pais in paises:
    paises.remove(pais)
    print(f"O país {pais} foi removido da lista.")
else:
    print("O país informado não está na lista.")

for i in paises:
    if i.upper() == pais.upper():
        paises.remove(i)
        break
else:    
    print ("país nao encontrado")
print(paises)    