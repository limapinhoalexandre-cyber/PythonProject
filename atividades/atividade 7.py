# atividade 7

lista_funcionarios = [] # cria vazia, modifica no while

while True:
    lista_funcionarios.append(input("Digite o nome do funcionario:"))

    opcao = input("Digite 1 para continuar, 2 para sair:")
    if opcao != "1":
        print(f"Todos os funcionários: {lista_funcionarios}")
        break

    lista_demitidos = [lista_funcionarios[0]]
    lista_aumento = [lista_funcionarios[1]]

    for index in lista_demitidos:
        print(f"Llista de demitidos: {index}")

    for index in lista_aumento:
        print(f"Lista de aumento: {index}")
