import os
from datetime import datetime
import time

from bicicletas import salvar_bicicletas

def carregar_locacoes():
    locacoes = {}

    try:
        arq = open('locacoes.txt', 'r')

        for linha in arq:
            dados = linha.strip().split(';')
            locacoes[int(dados[0])] = [dados[1], int(dados[2]), dados[3], dados[4], int(dados[5]), int(dados[6]), float(dados[7]), dados[8]]

        arq.close()
    except:
        locacoes = {}

    return locacoes

def salvar_locacoes(locacoes):
    arq = open('locacoes.txt', 'w')

    for idLocacao in locacoes:
        arq.write(str(idLocacao) + ';')
        arq.write(locacoes[idLocacao][0] + ';')
        arq.write(str(locacoes[idLocacao][1]) + ';')
        arq.write(locacoes[idLocacao][2] + ';')
        arq.write(locacoes[idLocacao][3] + ';')
        arq.write(str(locacoes[idLocacao][4]) + ';')
        arq.write(str(locacoes[idLocacao][5]) + ';')
        arq.write(str(locacoes[idLocacao][6]) + ';')
        arq.write(locacoes[idLocacao][7] + '\n')

    arq.close()


def validar_id_locacao(locacoes):
    idValido = False

    while idValido == False:
        idLocacao = input('Informe o ID da locação: ')

        if idLocacao == '':
            print('O ID da locação não pode ficar em branco.')
        elif not idLocacao.isdigit():
            print('O ID da locação deve conter apenas números.')
        elif int(idLocacao) in locacoes and locacoes[int(idLocacao)][7] == 'Ativa':
            print('Esse ID já está cadastrado.')
        else:
            idLocacao = int(idLocacao)
            idValido = True

    return idLocacao

def validar_cpf_cliente(clientes):
    cpfValido = False

    while cpfValido == False:
        cpfCliente = input('Informe o CPF do cliente: ')

        cpfCliente = cpfCliente.replace('.', '')
        cpfCliente = cpfCliente.replace('-', '')

        if cpfCliente == '':
            print('O CPF não pode ficar em branco.')
        elif cpfCliente not in clientes:
            print('Cliente não cadastrado.')
        elif clientes[cpfCliente][4] != 'Ativo':
            print('Cliente está inativo.')
        else:
            cpfValido = True

    return cpfCliente

def validar_id_bicicleta(bicicletas):
    idBicicletaValido = False

    while idBicicletaValido == False:
        idBicicleta = input('Informe o ID da bicicleta: ')

        if idBicicleta == '':
            print('O ID da bicicleta não pode ficar em branco.')
        elif not idBicicleta.isdigit():
            print('O ID da bicicleta deve conter apenas números.')
        elif int(idBicicleta) not in bicicletas:
            print('Essa bicicleta não está cadastrada.')
        elif bicicletas[int(idBicicleta)][4] != 'Ativa':
            print('Essa bicicleta está inativa.')
        elif bicicletas[int(idBicicleta)][2] == 'Alugada':
            print('Essa bicicleta já está alugada.')
        else:
            idBicicleta = int(idBicicleta)
            idBicicletaValido = True

    return idBicicleta

def validar_checkin():
    checkinValido = False

    while checkinValido == False:
        checkinLocacao = input('Informe a data e hora do check-in (dd/mm/aaaa hh:mm): ')

        if checkinLocacao == '':
            print('O check-in não pode ficar em branco.')
        else:
            try:
                datetime.strptime(checkinLocacao, '%d/%m/%Y %H:%M')
                checkinValido = True
            except ValueError:
                print('Data ou hora inválida. Utilize o formato dd/mm/aaaa hh:mm.')

    return checkinLocacao

def validar_checkout():
    checkoutValido = False

    while checkoutValido == False:
        checkoutLocacao = input('Informe a data e hora do check-out (dd/mm/aaaa hh:mm): ')

        if checkoutLocacao == '':
            print('O check-out não pode ficar em branco.')
        else:
            try:
                datetime.strptime(checkoutLocacao, '%d/%m/%Y %H:%M')
                checkoutValido = True
            except ValueError:
                print('Data ou hora inválida. Utilize o formato dd/mm/aaaa hh:mm.')

    return checkoutLocacao

def validar_atraso():
    atrasoValido = False

    while atrasoValido == False:
        atrasoLocacao = input('Informe o tempo de atraso em minutos: ')

        if atrasoLocacao == '':
            print('Informe 0 caso não tenha ocorrido atraso.')
        elif not atrasoLocacao.isdigit():
            print('Informe apenas números.')
        else:
            atrasoLocacao = int(atrasoLocacao)
            atrasoValido = True

    return atrasoLocacao

def validar_dias():
    diasValido = False

    while diasValido == False:
        diasLocacao = input('Informe a quantidade de dias da locação: ')

        if diasLocacao == '':
            print('A quantidade de dias não pode ficar em branco.')
        elif not diasLocacao.isdigit():
            print('Informe apenas números.')
        elif int(diasLocacao) <= 0:
            print('A quantidade de dias deve ser maior que zero.')
        else:
            diasLocacao = int(diasLocacao)
            diasValido = True

    return diasLocacao


def cadastrar_locacao(locacoes, clientes, bicicletas):
    print('Cadastro das informações da LOCAÇÃO:')
    print()

    idLocacao = validar_id_locacao(locacoes)
    print()

    cpfCliente = validar_cpf_cliente(clientes)
    print()

    idBicicleta = validar_id_bicicleta(bicicletas)
    print()

    checkinLocacao = validar_checkin()
    print()

    checkoutLocacao = validar_checkout()
    print()

    atrasoLocacao = validar_atraso()
    print()

    diasLocacao = validar_dias()

    valorLocacao = bicicletas[idBicicleta][3] * diasLocacao

    locacoes[idLocacao] = [cpfCliente, idBicicleta, checkinLocacao, checkoutLocacao, atrasoLocacao, diasLocacao, valorLocacao, 'Ativa']

    bicicletas[idBicicleta][2] = 'Alugada'

    salvar_locacoes(locacoes)
    salvar_bicicletas(bicicletas)

    print()
    print('LOCAÇÃO CADASTRADA COM SUCESSO!')
    print()

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def exibir_locacao(locacoes, clientes, bicicletas):
    print('Visualização das informações da LOCAÇÃO')
    print()

    idLocacao = int(input('Informe o ID da locação: '))
    print()

    if idLocacao in locacoes and locacoes[idLocacao][7] == 'Ativa':
        print('LOCAÇÃO ENCONTRADA!')

        cpfCliente = locacoes[idLocacao][0]
        idBicicleta = locacoes[idLocacao][1]

        print(f'''
        CLIENTE:
        Nome: {clientes[cpfCliente][0]}
        CPF: {cpfCliente}

        BICICLETA:
        ID: {idBicicleta}
        Marca: {bicicletas[idBicicleta][0]}
        Modelo: {bicicletas[idBicicleta][1]}
        Status: {bicicletas[idBicicleta][2]}

        LOCAÇÃO:
        Check-in: {locacoes[idLocacao][2]}
        Check-out: {locacoes[idLocacao][3]}
        Dias: {locacoes[idLocacao][5]}
        Atraso: {locacoes[idLocacao][4]} minutos
        Valor Total: R$ {locacoes[idLocacao][6]:.2f}
        ''')
    else:
        print('A locação não está na lista de cadastro!')

    time.sleep(4)

def atualizar_locacao(locacoes, clientes, bicicletas):
    os.system('cls')

    print('Atualização de dados da LOCAÇÃO')
    print()

    idLocacao = int(input('Informe o ID da locação que deseja-se atualizar: '))
    print()

    if idLocacao in locacoes and locacoes[idLocacao][7] == 'Ativa':

        print('LOCAÇÃO ENCONTRADA!')

        cpfCliente = locacoes[idLocacao][0]
        idBicicleta = locacoes[idLocacao][1]

        print(f'''
        CLIENTE:
        Nome: {clientes[cpfCliente][0]}
        CPF: {cpfCliente}

        BICICLETA:
        ID: {idBicicleta}
        Marca: {bicicletas[idBicicleta][0]}
        Modelo: {bicicletas[idBicicleta][1]}

        CHECK-IN: {locacoes[idLocacao][2]}
        CHECK-OUT: {locacoes[idLocacao][3]}
        ATRASO: {locacoes[idLocacao][4]} minutos
        DIAS: {locacoes[idLocacao][5]}
        VALOR: R$ {locacoes[idLocacao][6]:.2f}
        ''')

        print('Digite os novos dados:')
        print()

        novoCheckin = validar_checkin()
        print()

        novoCheckout = validar_checkout()
        print()

        novoAtraso = validar_atraso()
        print()

        novosDias = validar_dias()

        novoValor = bicicletas[idBicicleta][3] * novosDias

        locacoes[idLocacao] = [cpfCliente, idBicicleta, novoCheckin, novoCheckout, novoAtraso, novosDias, novoValor, locacoes[idLocacao][7]]

        salvar_locacoes(locacoes)

        print()
        print('DADOS ATUALIZADOS COM SUCESSO!')

    else:
        print('A locação não está na lista de cadastro!')

    time.sleep(4)

def excluir_locacao(locacoes, bicicletas):
    print('Exclusão de dados da LOCAÇÃO')
    print()

    idLocacao = int(input('Informe o ID da locação que deseja-se excluir: '))
    print()

    if idLocacao in locacoes and locacoes[idLocacao][7] == 'Ativa':
        print('LOCAÇÃO ENCONTRADA!')
        print()

        resposta = input('Deseja realmente excluir essa locação (s/n)? ').upper()
        print()

        if resposta == 'S':
            idBicicleta = locacoes[idLocacao][1]

            if bicicletas[idBicicleta][4] == 'Ativa':
                bicicletas[idBicicleta][2] = 'Disponível'

            locacoes[idLocacao][7] = 'Inativa'

            salvar_locacoes(locacoes)
            salvar_bicicletas(bicicletas)

            print('LOCAÇÃO EXCLUÍDA COM SUCESSO!')
            time.sleep(1)

        else:
            print('A LOCAÇÃO NÃO FOI EXCLUÍDA E CONTINUA NA LISTA DE CADASTRO.')
            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

    else:
        print('A locação não existe na lista de cadastro!')

        time.sleep(2)