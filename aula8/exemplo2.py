
try:
    numeros = [20,40,19]
    print(numeros[3])
except IndexError:
    print("Índice fora dos limites da lista.")
finally:
    print("Fecha os arquivos, encerrar conexao com o banco de dados")
    print("Programa finalizado.")