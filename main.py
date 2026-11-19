import os

ARQUIVO = 'produtos.csv'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu(qtd_produtos):
    print('\n--- Menu ---')
    print(f'Produtos cadastrados: {qtd_produtos}')
    print('1 - Cadastrar produto')
    print('2 - Consultar produto')
    print('3 - Listar produtos')
    print('4 - Alterar produto')
    print('0 - Sair')

def salvar_produtos(produtos):
    arquivo = open(ARQUIVO, 'w', encoding='utf-8')
    for produto in produtos:
        arquivo.write(f'{produto[0]};{produto[1]}\n')
    arquivo.close()

def carregar_produtos():
    produtos = []
    arquivo = open(ARQUIVO, 'r', encoding='utf-8')
    for linha in arquivo:
        partes = linha.strip().split(';')
        produtos.append((partes[0], float(partes[1])))
    arquivo.close()
    return produtos

def cadastrar_produto(produtos):
    clear_screen()
    print('\n---Cadastro---')
    nome = input('Nome do produto: ')
    preco_valido = False
    while not preco_valido:
        preco = float(input('Preço do produto (maior que zero): '))
        if preco > 0:
            preco_valido = True
        else:
            print('Preço inválido. Digite um valor maior que zero.')
    produtos.append((nome, preco))
    salvar_produtos(produtos)
    clear_screen()
    print('Mensagem: Produto cadastrado com sucesso!')

def consultar_produto(produtos):
    clear_screen()
    print('\n---Consulta---')
    nome_busca = input('Digite o nome do produto: ')
    encontrado = False
    i = 0
    while i < len(produtos):
        if produtos[i][0] == nome_busca:
            clear_screen()
            print(
                f'Produto encontrado: '
                f'{produtos[i][0]} - R$ {produtos[i][1]:.2f}'
            )
            encontrado = True
        i += 1
    if not encontrado:
        clear_screen()
        print(f'Produto {nome_busca} não encontrado.')

def listar_produtos(produtos):
    clear_screen()
    print('\n---Lista de produtos---')
    for produto in produtos:
        print(f'{produto[0]} - R$ {produto[1]:.2f}')

def alterar_produto(produtos):
    clear_screen()
    print('\n---Alteração---')
    nome_busca = input('Digite o nome do produto: ')

    posicao = -1
    i = 0
    while i < len(produtos):
        if produtos[i][0] == nome_busca:
            posicao = i
        i += 1

    if posicao == -1:
        clear_screen()
        print(f'Produto {nome_busca} não encontrado.')
        return

    novo_nome = input('Digite o novo nome do produto: ')
    if novo_nome == '':
        novo_nome = produtos[posicao][0]

    texto_preco = input('Digite o novo preço do produto: ')

    try:
        novo_preco = float(texto_preco)
    except ValueError:
        clear_screen()
        print('O preço deve ser um número válido...')
        return

    if novo_preco < 0:
        clear_screen()
        print('O número deve ser positivo...')
        return

    produtos[posicao] = (novo_nome, novo_preco)
    salvar_produtos(produtos)
    clear_screen()
    print('Produto alterado!')

if os.path.exists(ARQUIVO):
    produtos = carregar_produtos()
else:
    salvar_produtos(produtos)

continuar = True

while continuar:
    mostrar_menu(len(produtos))
    opcao = input('Escolha uma opção: ')
    if opcao == '1':
        cadastrar_produto(produtos)
    elif opcao == '2':
        consultar_produto(produtos)
    elif opcao == '3':
        listar_produtos(produtos)
    elif opcao == '4':
        alterar_produto(produtos)
    elif opcao == '0':
        continuar = False
    else:
        print('Opção inválida.')