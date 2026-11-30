# Calcule a media de 4 notas
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))
media = (nota1 + nota2 + nota3+ nota4) / 4
if media>=7:
     print("Aluno aprovado com média: {:.1f}".format(media))
else:
     print("Aluno reprovado com média: {:.1f}".format(media))
