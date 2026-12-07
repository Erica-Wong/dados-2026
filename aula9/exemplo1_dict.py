aluno = {
    "nome": "Antonio",
    "idade": 25,
    "curso": "Programacao"
}
aluno["curso"] = "programacao em Python"  # Alterando o valor da chave "curso"
aluno["peso"] = 80
aluno["ativo"] = True
aluno.update({"bairro": "centro", "uf": "RJ"})  # Atualizando os valores 

#for nome, curso in aluno.items():
 #   print(nome, curso)  # Imprime os valores do dicionário

#for valor in aluno.values():
#    print(valor)  # Imprime as chaves 

print(aluno.get("nome"))
#criando um dicionario vazio
aluno2 = {}
aluno2['nome'] = input("Digite o seu nome:")
aluno2['idade'] = int(input("Digite a idade:"))
aluno2['curso'] = input("Digite o curso:")
print(aluno2)

