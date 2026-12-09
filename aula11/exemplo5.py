joao ={'Maria','Pedro','Lucas','Julia'}
marina = {'Pedro','Julia','Amanda','Carlos'}


#quem sao as pessoas em comum que eles seguem
print(joao.intersection(marina))
print(joao&marina)

#quem apenas Marina segue e joao nao
print(marina-joao)
#quantas pessoas diferentes sao seguidas pelos dois? 6
print(len(marina.union(joao))) # print(len(maria|joao))