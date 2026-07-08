from datetime import datetime
import time
import os

def carregar_clientes():
    clientes = {}

    try:
        arq = open('clientes.txt', 'r')

        for linha in arq:
            dados = linha.strip().split(';')
            clientes[dados[0]] = [dados[1], dados[2], dados[3], dados[4], dados[5]]

        arq.close()
    except:
        clientes = {}

    return clientes

def salvar_clientes(clientes):
    arq = open('clientes.txt', 'w')

    for cpf in clientes:
        arq.write(cpf + ';')
        arq.write(clientes[cpf][0] + ';')
        arq.write(clientes[cpf][1] + ';')
        arq.write(clientes[cpf][2] + ';')
        arq.write(clientes[cpf][3] + ';')
        arq.write(clientes[cpf][4] + '\n')

    arq.close()


def validar_nome():
    nomeValido = False

    while nomeValido == False:

        nomeCliente = input('Informe o nome do cliente: ').strip()

        if nomeCliente == '':
            print('O nome não pode ficar em branco.')
        elif not nomeCliente.replace(' ', '').isalpha():
            print('O nome deve conter apenas letras.')
        elif ' ' not in nomeCliente:
            print('Informe o nome completo.')
        else:
            nomeValido = True

    return nomeCliente

def validar_cpf(clientes):
    cpfValido = False

    while cpfValido == False:

        cpfCliente = input('Informe o CPF do cliente: ')

        cpfCliente = cpfCliente.replace('.', '')
        cpfCliente = cpfCliente.replace('-', '')

        if cpfCliente == '':
            print('O CPF não pode estar vazio.')
        elif len(cpfCliente) != 11:
            print('O CPF deve conter 11 dígitos.')
        elif not cpfCliente.isdigit():
            print('O CPF deve conter apenas números.')
        elif cpfCliente == cpfCliente[0] * 11:
            print('CPF inválido.')
        elif cpfCliente in clientes and clientes[cpfCliente][4] == 'Ativo':
            print('Esse CPF já está cadastrado.')
        else:
            cpfValido = True

    return cpfCliente


def validar_telefone(clientes, telefoneAtual):
    telefoneValido = False

    while telefoneValido == False:

        telCliente = input('Informe o telefone do cliente: ')

        telCliente = telCliente.replace('(', '')
        telCliente = telCliente.replace(')', '')
        telCliente = telCliente.replace('-', '')
        telCliente = telCliente.replace(' ', '')

        if telCliente == '':
            print('O telefone está em branco.')
        elif not telCliente.isdigit():
            print('O telefone deve conter apenas números.')
        elif len(telCliente) != 10 and len(telCliente) != 11:
            print('O telefone deve possuir 10 ou 11 dígitos.')
        else:
            telefoneRepetido = False

            for cpf in clientes:
                if clientes[cpf][4] == 'Ativo':
                    if telCliente == clientes[cpf][1] and telCliente != telefoneAtual:
                        telefoneRepetido = True

            if telefoneRepetido == True:
                print('Esse telefone já está cadastrado.')
            else:
                telefoneValido = True

    return telCliente


def validar_email(clientes, emailAtual):
    emailValido = False

    while emailValido == False:

        emailCliente = input('Informe o e-mail do cliente: ')

        if emailCliente == '':
            print('O e-mail deve ser informado.')
        elif ' ' in emailCliente:
            print('O e-mail não deve possuir espaços.')
        elif '@' not in emailCliente:
            print('O e-mail deve conter @.')
        elif '.' not in emailCliente:
            print('O e-mail deve conter um domínio válido.')
        else:
            emailRepetido = False

            for cpf in clientes:
                if clientes[cpf][4] == 'Ativo':

                    if emailCliente.lower() == clientes[cpf][2].lower() and emailCliente.lower() != emailAtual.lower():
                        emailRepetido = True

            if emailRepetido == True:
                print('Esse e-mail já está cadastrado.')
            else:
                emailValido = True

    return emailCliente.lower()

def validar_data():
    dataValida = False

    while dataValida == False:
        dataNascimentoCliente = input('Informe a data de nascimento (dd/mm/aaaa): ')

        if dataNascimentoCliente == '':
            print('A data não pode ficar em branco.')
        else:
            try:
                datetime.strptime(dataNascimentoCliente, '%d/%m/%Y')
                dataValida = True
            except ValueError:
                print('Data inválida. Digite no formato dd/mm/aaaa.')

    return dataNascimentoCliente


def cadastrar_cliente(clientes):
    print('Cadastro das informações do CLIENTE')
    print()

    nomeCliente = validar_nome()
    print()

    cpfCliente = validar_cpf(clientes)
    print()

    telCliente = validar_telefone(clientes, '')
    print()

    emailCliente = validar_email(clientes, '')
    print()

    dataNascimentoCliente = validar_data()

    clientes[cpfCliente] = [nomeCliente, telCliente, emailCliente, dataNascimentoCliente, 'Ativo']

    salvar_clientes(clientes)

    print()
    print('CLIENTE CADASTRADO COM SUCESSO!')
    print()

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def exibir_cliente(clientes):
    print('Visualização das informações do CLIENTE')
    print()

    cpfCliente = input('Informe o CPF do cliente: ')

    cpfCliente = cpfCliente.replace('.', '')
    cpfCliente = cpfCliente.replace('-', '')

    print()

    if cpfCliente in clientes and clientes[cpfCliente][4] == 'Ativo':
        print('CLIENTE ENCONTRADO!')

        print(f'''
        NOME: {clientes[cpfCliente][0]}
        TELEFONE: {clientes[cpfCliente][1]}
        E-MAIL: {clientes[cpfCliente][2]}
        DATA DE NASCIMENTO: {clientes[cpfCliente][3]}
        ''')
    else:
        print('O cliente não está na lista de cadastro!')

    time.sleep(4)

def atualizar_cliente(clientes):
    os.system('cls')

    print('Atualização de dados do CLIENTE')
    print()

    cpfCliente = input('Informe o CPF do cliente que deseja-se atualizar: ')
    cpfCliente = cpfCliente.replace('.', '')
    cpfCliente = cpfCliente.replace('-', '')

    print()

    if cpfCliente in clientes and clientes[cpfCliente][4] == 'Ativo':
        print('CLIENTE ENCONTRADO!')

        print(f'''
        NOME: {clientes[cpfCliente][0]}
        TELEFONE: {clientes[cpfCliente][1]}
        E-MAIL: {clientes[cpfCliente][2]}
        DATA DE NASCIMENTO: {clientes[cpfCliente][3]}
        ''')

        print('Digite os novos dados:')
        print()

        novoNome = validar_nome()

        novoTelefone = validar_telefone(clientes, clientes[cpfCliente][1])

        novoEmail = validar_email(clientes, clientes[cpfCliente][2])

        novaData = validar_data()

        clientes[cpfCliente] = [novoNome, novoTelefone, novoEmail, novaData, clientes[cpfCliente][4]]

        salvar_clientes(clientes)

        print()
        print('DADOS ATUALIZADOS COM SUCESSO!')
    else:
        print('O cliente não existe na lista de cadastro!')

    time.sleep(4)

def excluir_cliente(clientes, locacoes):
    print('Exclusão de dados do CLIENTE')
    print()

    cpfCliente = input('Informe o CPF do cliente que deseja-se excluir: ')

    cpfCliente = cpfCliente.replace('.', '')
    cpfCliente = cpfCliente.replace('-', '')

    print()

    if cpfCliente in clientes and clientes[cpfCliente][4] == 'Ativo':
        print('CLIENTE ENCONTRADO!')
        print()

        clientePossuiLocacao = False

        for idLocacao in locacoes:
            if locacoes[idLocacao][0] == cpfCliente and locacoes[idLocacao][7] == 'Ativa':
                clientePossuiLocacao = True

        if clientePossuiLocacao == True:
            print('Esse cliente possui locações cadastradas e não pode ser excluído.')
        else:
            resposta = input('Deseja realmente excluir esse cliente (s/n)? ').upper()
            print()

            if resposta == 'S':
                clientes[cpfCliente][4] = 'Inativo'

                salvar_clientes(clientes)

                print('CLIENTE EXCLUÍDO COM SUCESSO!')
            else:
                print('O CLIENTE NÃO FOI EXCLUÍDO.')
                input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

    else:
        print('O cliente não existe na lista de cadastro!')

    time.sleep(4)