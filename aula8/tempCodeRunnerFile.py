try:
    numero = int(input("Digite um número: "))
    print(60/numero)
except ValueError:
    print("Por favor, digite um número válido.")
except ZeroDivisionError:
    print("Não é possível dividir por zero.")
print("Programa finalizado.")