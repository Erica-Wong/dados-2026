times = ("Flamengo", "Vasco", "Botafogo", "Fluminense", "America", "Serrano")

print(sorted(times)) #ordena em ordem alfabética
print(tuple(reversed(times))) #ordena em ordem inversa
print(sorted(times, reverse=True)) #ordena em ordem alfabética inversa

times2 = ((1, "Flamengo"), 
          (2, "Vasco"), 
          (3, "Botafogo"), 
          (4, "Fluminense"), 
          (5, "America"), 
          (6, "Serrano"))
print(sorted(times2, key=lambda time:time[0], reverse=True)) #ordena em ordem alfabética pelo segundo elemento da tupla