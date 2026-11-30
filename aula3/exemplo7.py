idade = int(input("Digite a idade: "))
if idade <0:
    print("Idade inválida. Digite um valor maior ou igual a 0.")
if idade <12:
    print("Criança")
elif idade >=12 and idade <18:  
    print("Adolescente")
elif idade >= 18:
    print("adulto")
else:
    print("menor de idade")