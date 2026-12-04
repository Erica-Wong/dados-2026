# criar um algoritmo que leia uma idade e caso o usuario digite
# letras, idade negativas e acima de 130
import traceback
try:
    idade = int(input("Digite a idade: "))
    if idade < 0:
        raise ValueError("Idade não pode ser negativa.")
    elif idade > 130:
        raise ValueError("Idade não pode ser maior que 130.")
    else:
        print(f"Idade válida: {idade}")
except ValueError as erro:
    if "invalid literal for int()" in str(erro):
        print("Erro: Voce digitou letras ou caracteres não numéricos.")
    else: 
        print(f"Erro: {erro}")    
    #traceback.print_exc()