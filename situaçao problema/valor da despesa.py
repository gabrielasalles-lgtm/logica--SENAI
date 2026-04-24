# despesas
valor_total = 0
qtd = 0
opcao = ""
while opcao != "0":
    notas = []

def cadastrar_nota():
    try:
        nota = float(input("Digite a nota (0 a 100): "))
        if 0 <= nota <= 100:
            notas.append(nota)
            print("Nota cadastrada com sucesso!\n")
        else:
            print("A nota deve estar entre 0 e 100.\n")
    except ValueError:
        print("Digite um valor numérico válido.\n")

def exibir_notas():
    if notas:
        print("Notas cadastradas:", notas, "\n")
    else:
        print("Nenhuma nota cadastrada.\n")

def notas_crescente():
    if notas:
        print("Notas em ordem crescente:", sorted(notas), "\n")
    else:
        print("Nenhuma nota cadastrada.\n")

def quantidade_notas():
    print("Quantidade de notas:", len(notas), "\n")

def calcular_media():
    if notas:
        return sum(notas) / len(notas)
    return 0

def notas_acima_abaixo_media():
    if notas:
        media = calcular_media()
        acima = [n for n in notas if n > media]
        abaixo = [n for n in notas if n < media]

        print(f"Média: {media:.2f}")
        print("Notas acima da média:", acima)
        print("Notas abaixo da média:", abaixo, "\n")
    else:
        print("Nenhuma nota cadastrada.\n")

def maior_menor_nota():
    if notas:
        print("Maior nota:", max(notas))
        print("Menor nota:", min(notas), "\n")
    else:
        print("Nenhuma nota cadastrada.\n")

def menu():
    while True:
        print("=== MENU ===")
        print("1 - Cadastrar nota")
        print("2 - Exibir notas")
        print("3 - Notas em ordem crescente")
        print("4 - Quantidade de notas")
        print("5 - Média das notas")
        print("6 - Notas acima/abaixo da média")
        print("7 - Maior e menor nota")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_nota()
        elif opcao == "2":
            exibir_notas()
        elif opcao == "3":
            notas_crescente()
        elif opcao == "4":
            quantidade_notas()
        elif opcao == "5":
            print(f"Média das notas: {calcular_media():.2f}\n")
        elif opcao == "6":
            notas_acima_abaixo_media()
        elif opcao == "7":
            maior_menor_nota()
        elif opcao == "0":
            print("Encerrando programa...")
            break
        else:
            print("Opção inválida!\n")

menu()
    opcao = input("digite uma opcao:")
    
    if opcao == "1":
        despesa = float(input("digite o valor da despesa:" ))
        valor_total = valor_total + despesa
        qtd = qtd + 1
        
    elif opcao == "2":
        print(f"A quantidade de despesa {qtd} o valor total é {valor_total} reais")
   
    elif opcao == "3":
        quantidade_pessoas = int(input("digite a quantidade de pessoas: "))
        divisao = valor_total /quantidade_pessoas
        print(f"cada pessoa vai pagar {divisao} reais")        
                   
