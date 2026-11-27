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
        arquivo.write(f'{produto[0]},{produto[1]}\n')
    arquivo.close()

def carregar_produtos():
    produtos = []
    arquivo = open(ARQUIVO, 'r', encoding='utf-8')
    for linha in arquivo:
        partes = linha.strip().split(',')
        produtos.append((partes[0],float(partes[1])))
    arquivo.close()
    return produtos

def formatar_produto(nome, preco):
    return f'{nome} - R$ {preco:.2f}'

def buscar_produto(produtos, nome):
    for produto in produtos:
        if produto[0].lower() == nome.lower():
            return produto
    return None

def validar_preco(texto):
    try:
        preco = float(texto)
    except ValueError:
        return None
    if preco <= 0:
        return None
    return preco

def cadastrar_produto(produtos):
    clear_screen()
    print('\n---Cadastro---')
    nome = input('Nome do produto: ')
    preco_valido = False
    while not preco_valido:
        preco = validar_preco(input('Preço do produto (maior que zero): '))
        if preco is not None:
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
    produto = buscar_produto(produtos, nome_busca)
    clear_screen()
    if produto is None:
        print(f'Produto {nome_busca} não encontrado.')
    else:
        print(f'Produto encontrado: {formatar_produto(produto[0], produto[1])}')

def listar_produtos(produtos):
    clear_screen()
    print('\n---Lista de produtos---')
    for produto in produtos:
        print(formatar_produto(produto[0], produto[1]))

def alterar_produto(produtos):
    clear_screen()
    print('\n---Alteração---')
    nome_busca = input('Digite o nome do produto: ')

    produto = buscar_produto(produtos, nome_busca)

    if produto is None:
        clear_screen()
        print(f'Produto {nome_busca} não encontrado.')
        return

    novo_nome = input('Digite o novo nome do produto: ')
    if novo_nome == '':
        novo_nome = produto[0]

    novo_preco = validar_preco(input('Digite o novo preço do produto: '))

    if novo_preco is None:
        clear_screen()
        print('Preço inválido. Digite um valor maior que zero.')
        return

    produtos[produtos.index(produto)] = (novo_nome, novo_preco)
    salvar_produtos(produtos)
    clear_screen()
    print('Produto alterado!')

if os.path.exists(ARQUIVO):
    produtos = carregar_produtos()
else:
    produtos = []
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