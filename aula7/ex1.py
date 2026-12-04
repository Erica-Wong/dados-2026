# Faça um exercício para leitura de dados de uma eleição
# 1- Candidato - X
# 2- Candidato - Y
# 3- Branco
# 0- Encerrar Votação
# Qualquer opção diferente anulará o voto
# No final deverá ser exibido o total de votos e o percentual de voto de todos candidados.

candidato_x = 0
candidato_y = 0
branco = 0  

for i in range(100):  # Limite de 100 votos para o exemplo
    voto = input("Digite o número do candidato (1 - X, 2 - Y, 3 - Branco, 0 - Encerrar): ")
    
    if voto == '1':
        candidato_x += 1
    elif voto == '2':
        candidato_y += 1
    elif voto == '3':
        branco += 1
    elif voto == '0':
        break
    else:
        print("Voto anulado.")

