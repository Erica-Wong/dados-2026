# Uma empresa paga R$10.00 por hora normal trabalhada e R$ 15.00 por hora extra. Escreva um algoritmo que leia o total de horas normais trabalhadas e o total de horas extras trabalhadas por um empregado em um ano e calcule o salário anual deste trabalhador. 

hora_normal = int(input("Digite a hora normal: "))
hora_extra = int(input("Digite a hora extra: "))
salario_final = (hora_normal * 10) + (hora_extra * 15)
print(f"O salário final do funcionário é de R${salario_final}.")