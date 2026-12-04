# Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
#O programa deverá:
#Solicitar o nome dos produtos.
#Armazenar os nomes em uma lista chamada produtos.
#Solicitar a quantidade em estoque de cada produto.
#Armazenar as quantidades em uma lista chamada quantidades.
# Utilizar try e except para tratar entradas inválidas.
#Utilizar raise para gerar erros personalizados quando:
#    A quantidade informada for negativa.
#    A quantidade informada for maior que 1000.
#    O nome do produto estiver vazio.

# Exibir todos os produtos e suas respectivas quantidades.
# Calcular e exibir o total de produtos em estoque.
# Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto

import traceback
produtos = []
quantidades = []
while True:
    try:
        nome_produto = input("Digite o nome do produto (ou 'sair' para encerrar): ")
        if nome_produto.lower() == 'sair':
            break
        if not nome_produto.strip():
            raise ValueError("O nome do produto não pode estar vazio.")
        
        quantidade = int(input(f"Digite a quantidade em estoque para {nome_produto}: "))
        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        elif quantidade > 1000:
            raise ValueError("A quantidade não pode ser maior que 1000.")
        elif quantidade >0 and quantidade <=1000:
            print(f"Produto '{nome_produto}' com quantidade {quantidade} cadastrado com sucesso.")
            produtos.append(nome_produto)
            quantidades.append(quantidade)
    
    except ValueError as erro:
        print(f"Erro: {erro}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")