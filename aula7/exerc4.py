#Ler uma lista com 4 notas, em seguida o programa deve exibir as notas e a média.

notas = [5,8,9,8]
for i in range(4):
    nota = float(input("Digite a nota: "))
    notas.append(nota)

print("Notas:", notas)
print("Média:", sum(notas) / len(notas))