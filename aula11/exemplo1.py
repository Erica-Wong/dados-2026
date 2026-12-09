#Desempacotamento (unpacking)
pessoa = ['Jorge',18,'Programador','Java']
a, *b = pessoa #*pega o restante dos dados
*c, d = pessoa
print(c)
print(d)