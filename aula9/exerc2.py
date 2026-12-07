# 2)Crie um programa em Python utilizando um dicionário abaixo para 
# armazenar os livros, seus autores e os anos de publicação.
# O programa deverá:

#Exibir todos os livros cadastrados e suas informações.
#Permitir pesquisar um livro pelo título.
#Permitir cadastrar um novo livro.
#Permitir alterar o autor de um livro cadastrado.
#Permitir excluir um livro do dicionário.
#Exibir a quantidade total de livros cadastrados.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

while True:

    print("\n===== BIBLIOTECA =====")
    print("1 - Exibir todos os livros")
    print("2 - Pesquisar livro")
    print("3 - Cadastrar novo livro")
    print("4 - Alterar autor")
    print("5 - Excluir livro")
    print("6 - Quantidade de livros")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    # 1 - Exibir todos os livros
    if opcao == "1":

        for titulo, informacoes in biblioteca.items():
            print("\nTítulo:", titulo)
            print("Autor:", informacoes["autor"])
            print("Ano:", informacoes["ano"])
            print("Status:", informacoes["status"])

    # 2 - Pesquisar livro
    elif opcao == "2":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            print("\nLivro encontrado!")
            print("Título:", titulo)
            print("Autor:", biblioteca[titulo]["autor"])
            print("Ano:", biblioteca[titulo]["ano"])
            print("Status:", biblioteca[titulo]["status"])
        else:
            print("Livro não encontrado!")

    # 3 - Cadastrar novo livro
    elif opcao == "3":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            print("Este livro já está cadastrado!")
        else:
            autor = input("Digite o autor: ")
            ano = int(input("Digite o ano de publicação: "))

            biblioteca[titulo] = {
                "autor": autor,
                "ano": ano,
                "status": "Disponível"
            }

            print("Livro cadastrado com sucesso!")

    # 4 - Alterar autor
    elif opcao == "4":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            novo_autor = input("Digite o novo autor: ")
            biblioteca[titulo]["autor"] = novo_autor

            print("Autor alterado com sucesso!")
        else:
            print("Livro não encontrado!")

    # 5 - Excluir livro
    elif opcao == "5":

        titulo = input("Digite o título do livro: ")

        if titulo in biblioteca:
            del biblioteca[titulo]
            print("Livro excluído com sucesso!")
        else:
            print("Livro não encontrado!")

    # 6 - Quantidade de livros
    elif opcao == "6":

        print("Total de livros cadastrados:", len(biblioteca))

    # 0 - Sair
    elif opcao == "0":

        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida! Tente novamente.")
