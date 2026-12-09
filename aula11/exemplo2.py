usuario = {
    "nome":"Mariana",
    "idade":30,
    "endereco":{"rua":"Rua Bingen","bairro":"Bingen"}
}

#imprimindo conteudo do dicionario
def apresentar(nome, idade,endereco):
    print(nome)
    print(idade)
    print(endereco["rua"],endereco["bairro"])

#apresentar(usuario["nome"],usuario["idade"])
apresentar(**usuario) #atribuindo ao dicionario completo

numeros=[10,40, 60]
def somar(a,b,c):
    print(a+b+c)
somar(*numeros)