funcionarios  = (
    ("Ana", 5000),
    ("Cristina", 9000),
    ("Arthur", 3500)
)

for f in funcionarios:
    print(f[1]) #imprime o segundo elemento da tupla

# mostra o total geral paga aos funcionários
total = 0
for f in funcionarios:
    total += f[1]
print(f"Total pago aos funcionários: {total}")  