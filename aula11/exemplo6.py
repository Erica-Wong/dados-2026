estoque = {'notebook','mouse','teclado','monitor'}
pedido = {'mouse', 'monitor','impressora'}

# quais produtos disponiveis?
print(estoque.intersection(pedido))

# quais produtos indisponiveis?
print(pedido.difference(estoque))