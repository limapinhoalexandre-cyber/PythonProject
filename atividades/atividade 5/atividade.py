
# ==========================================
# LISTA DE EXERCICIOS - ESTRUTURA WHILE
# ATIVIDADE 6
# ==========================================


# QUESTAO 1 - CONTAGEM REGRESSIVA

print("QUESTAO 1 - CONTAGEM REGRESSIVA")

contador = 10

while contador >= 1:
    print(contador)
    contador -= 1

print("Foguete lancado!")


# QUESTAO 2 - VALIDACAO DE SENHA

print("\nQUESTAO 2 - VALIDACAO DE SENHA")

senha_correta = "123456"
senha = input("Digite a senha: ")

while senha != senha_correta:
    print("Senha incorreta. Tente novamente.")
    senha = input("Digite a senha: ")

print("Acesso permitido!")


# QUESTAO 3 - SOMADOR DE NUMEROS

print("\nQUESTAO 3 - SOMADOR DE NUMEROS")

soma = 0
numero = int(input("Digite um numero (0 para encerrar): "))

while numero != 0:
    soma += numero
    numero = int(input("Digite outro numero (0 para encerrar): "))

print("A soma dos numeros digitados foi:", soma)


# QUESTAO 4 - MENU INTERATIVO

print("\nQUESTAO 4 - MENU INTERATIVO")

opcao = 0

while opcao != 2:
    print("\nMENU")
    print("1 - Mostrar saudacao")
    print("2 - Sair do programa")

    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        print("Ola, seja muito bem-vindo(a)!")
    elif opcao != 2:
        print("Opcao invalida!")

print("Programa encerrado.")


# QUESTAO 5 - TABUADA SIMPLES

print("\nQUESTAO 5 - TABUADA SIMPLES")

numero = int(input("Digite um numero para ver a tabuada: "))

contador = 1

while contador <= 10:
    resultado = numero * contador
    print(numero, "x", contador, "=", resultado)
    contador += 1


# QUESTAO 6 - JOGO DA ADIVINHACAO

print("\nQUESTAO 6 - JOGO DA ADIVINHACAO")

numero_secreto = 14
tentativas = 0

palpite = int(input("Tente adivinhar o numero secreto: "))
tentativas += 1

while palpite != numero_secreto:
    print("Voce errou! Tente novamente.")
    palpite = int(input("Digite outro palpite: "))
    tentativas += 1

print("Parabens! Voce acertou o numero secreto em", tentativas, "tentativas!")


# QUESTAO 7 - CONTROLE DE ORCAMENTO

print("\nQUESTAO 7 - CONTROLE DE ORCAMENTO")

orcamento = 500.00

while orcamento > 0:
    print("\nSaldo atual: R$", round(orcamento, 2))

    gasto = float(input("Digite o valor do gasto: R$ "))

    orcamento -= gasto

    print("Saldo restante: R$", round(orcamento, 2))

print("Atencao: Voce ficou sem saldo ou estourou seu orcamento!")
