# Na lista abaixo retire os espaços e transforme em maiúsculo

produtos = ['Fogão',' Geladeira','Kindle','Som']

for i in range(len(produtos)):
    produtos[i] = produtos[i].strip().upper()
print(produtos)    

