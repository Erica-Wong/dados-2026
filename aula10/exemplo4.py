# funcoes com mais de um retorno
def operacoes(a,b):
    return a+b, a-b, a*b, a/b 

soma, sub, mult, div = operacoes(10,2)
print(f"soma:{soma}")
print(f"subtracao:{sub}")
print(f"mutlipicacao:{mult}")
print(f"divisao:{div}")

div=operacoes(10,2)
print(f"Divisao:{div[3]}")