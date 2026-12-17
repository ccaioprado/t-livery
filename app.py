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

def procurar_tenis():

    tenis_1 = {"nome": "Nike Dunk",
               "numero" : 41,
               "cor" : "Preto com branco",
               "valor" : 200
            }
    tenis_2 = {"nome": "Adidas Springblade",
               "numero" : 39,
               "cor" : "Laranja",
               "valor" : 50
            }
    tenis_3 = {"nome": "Puma Sueda",
               "numero" : 43,
               "cor" : "Preto com branco",
               "valor" : 350
            }
    tenis_4 = {"nome": "Nike Air Max 97",
               "numero" : 40,
               "cor" : "Preto com prata",
               "valor" : 600
            }

    
    print(f'''   
    
    Tênis: {tenis_1["nome"]}
    Número: {tenis_1["numero"]}
    Cor disponível: {tenis_1["cor"]}
    Valor: {tenis_1["valor"]} R$
''')
    
    print(f'''   
    
    Tênis: {tenis_2["nome"]}
    Número: {tenis_2["numero"]}
    Cor disponível: {tenis_2["cor"]}
    Valor: {tenis_2["valor"]} R$
''')
    
    print(f'''   
    
    Tênis: {tenis_3["nome"]}
    Número: {tenis_3["numero"]}
    Cor disponível: {tenis_3["cor"]}
    Valor: {tenis_3["valor"]} R$
''')
    
    print(f'''   
    
    Tênis: {tenis_4["nome"]}
    Número: {tenis_4["numero"]}
    Cor disponível: {tenis_4["cor"]}
    Valor: {tenis_4["valor"]} R$
''')

boas_vindas()

obter_nome_cliente()

opcao_escolhida = opcoes_menu()

match opcao_escolhida:
    case "1": 
        procurar_tenis()
    case "2":
        print('Você selecionou a opção "Visualizar minhas compras"')
    case "3":
        print('Você selecionou a opção "Sair"')