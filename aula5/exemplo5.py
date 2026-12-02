#liste os numeros pares de 1 a 10
for i in range(1,11):
    if i % 2 == 0:
        print(i)

numero_final = int(input("Digite o número: "))
numero_inicial = 2

while numero_inicial <= numero_final:
    if numero_inicial % 2 == 0:
        print(f"{numero_inicial} é par.")
    numero_inicial = numero_inicial + 1