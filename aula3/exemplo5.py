#ternario
idade = int(input("Digite a idade: "))
resposta = "maior de idade" if idade >= 18 else "menor de idade"
print(resposta)

a=10
b=5
maior = a if a > b else b
print(f"O maior número é: {maior}")

nota = 8
situacao = "Aprovado com louvor" if nota >= 9 else "Aprovado" if nota >= 7 else "Reprovado"
print(situacao)
# teste com valores booleanos
ativo = True
if ativo:
    print("O recurso esta ok.")
else:
    print("O recurso esta desativado.")