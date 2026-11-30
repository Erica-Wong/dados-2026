valor1 = float(input("Digite o primeiro valor: "))
operacao = input("Digite a operação (+, -, *, /): ")
valor2 = float(input("Digite o segundo valor: "))
if operacao == "+":
    resultado = valor1 + valor2
    print("O resultado da soma é:", resultado)
elif operacao == "-":
    resultado = valor1 - valor2
    print("O resultado da subtração é:", resultado)
elif operacao == "*":
    resultado = valor1 * valor2
    print("O resultado da multiplicação é:", resultado)
elif operacao == "/":
    if valor2 != 0:
        resultado = valor1 / valor2
        print("O resultado da divisão é:", resultado)
    else:
        print("Erro: Divisão por zero não é permitida.")