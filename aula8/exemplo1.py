try:
    numero = int(input("Digite um número: "))
    print(60/numero)
except ValueError:
    print("Por favor, digite um número válido.")
except ZeroDivisionError:
    print("Não é possível dividir por zero.")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")
print("Programa finalizado.")