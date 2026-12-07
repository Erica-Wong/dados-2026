pessoa = ("João", 30, "Solteiro", ("Programador","Java"))
print(type(pessoa))
print(len(pessoa))
print(pessoa[0],pessoa[1],pessoa[2],pessoa[3][0],pessoa[3][1])

pessoa_antiga = pessoa
pessoa = pessoa + ('joao@gmail.com',)
print(pessoa_antiga)
print(pessoa)