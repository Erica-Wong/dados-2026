def soma(a,b):
    #resultado = a+b
    #return resultado
    return a + b

print(f"Resultado:{soma(20,40)}")
resultado = soma(20,40)
print(resultado)

# Parametros nomeados
def cadastro(nome, idade):
    print(nome, idade)

cadastro(idade=20,nome = "Roberto")

# parametros default
def saudar(nome="Visitante"):
    print(nome)
saudar()
saudar("Roni")