def boas_vindas():
    print('Seja bem vindo ao T-livery, o primeiro delivery de tênis')

def obter_nome_cliente():
    nome_cliente = input('Para começar, nos informe seu nome: ')
    print(f'Seja bem vindo {nome_cliente}!')

def opcoes_menu():
    opcao = input('''

    O que deseja fazer hoje?


    1 - Procurar tênis

    2 - Visualizar minhas compras

    3 - Sair do app.

    ''')

    return opcao




boas_vindas()

obter_nome_cliente()

opcao_escolhida = opcoes_menu()

match opcao_escolhida:
    case "1": 
        print('Você selecionou a opção "Procurar tênis"')
    case "2":
        print('Você selecionou a opção "Visualizar minhas compras"')
    case "3":
        print('Você selecionou a opção "Sair"')