import time

def listar_clientes(clientes):
    print('LISTAGEM DE TODOS OS CLIENTES:')
   
    encontrou = False

    for cpf in clientes:
        if clientes[cpf][4] == 'Ativo':
            encontrou = True

            print(f'''
            CPF: {cpf}
            NOME: {clientes[cpf][0]}
            TELEFONE: {clientes[cpf][1]}
            E-MAIL: {clientes[cpf][2]}
            DATA DE NASCIMENTO: {clientes[cpf][3]}
            STATUS: {clientes[cpf][4]}
            ''')

    if encontrou == False:
        print()
        print('Não existem clientes cadastrados.')

    time.sleep(4)

def clientes_mes_nascimento(clientes):
    mes = input('Informe o mês (01 a 12): ')

    encontrou = False

    for cpfCliente in clientes:
        if clientes[cpfCliente][4] == 'Ativo':
            mesNascimento = clientes[cpfCliente][3].split('/')[1]

            if mesNascimento == mes:
                print(f'''
                NOME: {clientes[cpfCliente][0]}
                DATA: {clientes[cpfCliente][3]}
                ''')

                encontrou = True

    if encontrou == False:
        print()
        print('Nenhum cliente encontrado.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def clientes_bicicleta_alugada(clientes, bicicletas, locacoes):
    print('CLIENTES QUE POSSUEM BICICLETA ALUGADA: ')

    for idLocacao in locacoes:
        cpf = locacoes[idLocacao][0]
        idBike = locacoes[idLocacao][1]

        if locacoes[idLocacao][7] == 'Ativa' and bicicletas[idBike][2] == 'Alugada':
            print(f'''
            CLIENTE:
            {clientes[cpf][0]}

            BICICLETA:
            {bicicletas[idBike][0]}
            {bicicletas[idBike][1]}
            ''')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')


def listar_bicicletas(bicicletas):
    print('LISTAGEM DE TODAS AS BICICLETAS: ')

    encontrou = False

    for idBicicleta in bicicletas:
        if bicicletas[idBicicleta][4] == 'Ativa':
            encontrou = True

            print(f'''
            ID: {idBicicleta}
            MARCA: {bicicletas[idBicicleta][0]}
            MODELO: {bicicletas[idBicicleta][1]}
            STATUS: {bicicletas[idBicicleta][2]}
            VALOR DA DIÁRIA: R$ {bicicletas[idBicicleta][3]:.2f}
            ''')

    if encontrou == False:
        print()
        print('Não existem bicicletas cadastradas.')
        
    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def bicicletas_faixa_preco(bicicletas):
    valor = float(input('Informe o valor mínimo: '))

    for idBicicleta in bicicletas:
        if bicicletas[idBicicleta][4] == 'Ativa':
            if bicicletas[idBicicleta][3] >= valor:
                print(f'''
                ID: {idBicicleta}
                MARCA: {bicicletas[idBicicleta][0]}
                MODELO: {bicicletas[idBicicleta][1]}
                VALOR: R$ {bicicletas[idBicicleta][3]:.2f}
                ''')
            else:
                print()
                print('Não há bicicletas nessa faixa de preço.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def bicicletas_alugadas_mais_2_dias(clientes, bicicletas, locacoes):
    print('BICICLETAS ALUGADAS POR MAIS DE 2 DIAS:')

    encontrou = False

    for idLocacao in locacoes:
        if locacoes[idLocacao][7] == 'Ativa' and locacoes[idLocacao][5] > 2:
            cpf = locacoes[idLocacao][0]
            idBicicleta = locacoes[idLocacao][1]

            print(f'''
            ID DA LOCAÇÃO: {idLocacao}
            CLIENTE: {clientes[cpf][0]}
            BICICLETA: {bicicletas[idBicicleta][0]} {bicicletas[idBicicleta][1]}
            DIAS DA LOCAÇÃO: {locacoes[idLocacao][5]}
            VALOR: R$ {locacoes[idLocacao][6]:.2f}
            ''')

            encontrou = True

    if encontrou == False:
        print()
        print('Nenhuma bicicleta foi alugada por mais de 2 dias.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')


def listar_locacoes(locacoes, clientes, bicicletas):
    print('LISTAGEM DE TODAS AS LOCAÇÕES: ')

    encontrou = False

    for idLocacao in locacoes:
        if locacoes[idLocacao][7] == 'Ativa':
            encontrou = True

            cpfCliente = locacoes[idLocacao][0]
            idBicicleta = locacoes[idLocacao][1]

            print(f'''
            ID DA LOCAÇÃO: {idLocacao}

            CLIENTE: {clientes[cpfCliente][0]}
            CPF: {cpfCliente}

            BICICLETA
            ID: {idBicicleta}
            MARCA: {bicicletas[idBicicleta][0]}
            MODELO: {bicicletas[idBicicleta][1]}

            CHECK-IN DA LOCAÇÃO: {locacoes[idLocacao][2]}
            CHECK-OUT DA LOCAÇÃO: {locacoes[idLocacao][3]}
            ATRASO: {locacoes[idLocacao][4]} minutos
            DIAS DA LOCAÇÃO: {locacoes[idLocacao][5]}
            VALOR DA LOCAÇÃO: R${locacoes[idLocacao][6]:.2f}
            ''')
    
    if encontrou == False:
        print()
        print('Não existem locações cadastradas.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def locacoes_com_atraso(locacoes, clientes, bicicletas):
    print('LISTAGEM DE LOCAÇÕES COM ATRASO: ')

    encontrou = False

    for idLocacao in locacoes:

        if locacoes[idLocacao][7] == 'Ativa' and locacoes[idLocacao][4] > 0:
            cpfCliente = locacoes[idLocacao][0]
            idBicicleta = locacoes[idLocacao][1]

            print(f'''
            ID DA LOCAÇÃO: {idLocacao}

            CLIENTE: {clientes[cpfCliente][0]}
            CPF: {cpfCliente}

            BICICLETA
            ID: {idBicicleta}
            MARCA: {bicicletas[idBicicleta][0]}
            MODELO: {bicicletas[idBicicleta][1]}

            CHECK-IN DA LOCAÇÃO: {locacoes[idLocacao][2]}
            CHECK-OUT DA LOCAÇÃO: {locacoes[idLocacao][3]}
            ATRASO: {locacoes[idLocacao][4]} minutos
            DIAS DA LOCAÇÃO: {locacoes[idLocacao][5]}
            VALOR DA LOCAÇÃO: R${locacoes[idLocacao][6]:.2f}
            ''')

            encontrou = True

    if encontrou == False:
        print()
        print('Não existem locações com atraso.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def locacoes_sem_atraso_cliente_a(locacoes, clientes, bicicletas):
    print("LOCAÇÕES SEM ATRASO DE CLIENTES QUE INICIAM COM A LETRA 'A': ")

    encontrou = False

    for idLocacao in locacoes:
        if locacoes[idLocacao][7] == 'Ativa':
            cpfCliente = locacoes[idLocacao][0]

            if clientes[cpfCliente][0].upper().startswith('A') and locacoes[idLocacao][4] == 0:
                idBicicleta = locacoes[idLocacao][1]

                print(f'''
                ID DA LOCAÇÃO: {idLocacao}

                CLIENTE: {clientes[cpfCliente][0]}
                CPF: {cpfCliente}

                BICICLETA:
                Marca: {bicicletas[idBicicleta][0]}
                Modelo: {bicicletas[idBicicleta][1]}

                CHECK-IN: {locacoes[idLocacao][2]}
                CHECK-OUT: {locacoes[idLocacao][3]}
                DIAS: {locacoes[idLocacao][5]}
                VALOR: R$ {locacoes[idLocacao][6]:.2f}
                ''')

                encontrou = True

    if encontrou == False:
        print()
        print('Nenhuma locação encontrada.')

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

