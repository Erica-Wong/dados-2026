nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))
print(f"{nome} tem {idade} anos de idade e {altura} de altura.")
print(type(nome), type(idade), type(altura))

print("o nome do aluno e %s, ele tem %d anos de idade e %.2f de altura." %(nome, idade, altura))