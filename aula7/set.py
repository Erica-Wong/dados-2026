numeros =[10,4,9,10,5,4,30,20]
nums = list(set(numeros)) # comando list(set()) para eliminar duplicados

print(nums)

cores = ["verde", "azul", "amarelo", "preto", "branco"]
cores2 = ["rosa","marrom","cinza","laranja"]
cores3 = cores
cores.sort() # comando sort() para ordenar a lista
sorted(cores) # comando sorted() para ordenar a lista
print(sorted(cores)) 

print(id(cores))
print(id(cores2))
print(id(cores3))
