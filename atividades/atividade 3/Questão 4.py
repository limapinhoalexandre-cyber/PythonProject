#Questão 4
nota1 = float(input("Digite a Nota 1: "))
nota2 = float(input("Digite a Nota 2: "))
frequencia = float(input("Digite a porcentagem de frequência: "))

media = (nota1 + nota2) / 2

aprovado = media >= 6.0 and frequencia >= 75

print("Média:", media)
print(aprovado)