a = {1,2,3,4}
b = {3,4,5,6}

#print(a|b)
print(a.union(b))

#print(b-a)
#print(b.difference(a))

#print(a&b)
print(a.intersection(b))

print(a^b)
print(a.symmetric_difference(b))

print(a<=b) # verifica se todos os elementos de a estao em b
print(a.issubset(b))