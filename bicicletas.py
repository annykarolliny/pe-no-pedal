import time
import os

def carregar_bicicletas():
    bicicletas = {}

    try:
        arq = open('bicicletas.txt', 'r')

        for linha in arq:
            dados = linha.strip().split(';')
            bicicletas[int(dados[0])] = [dados[1], dados[2], dados[3], float(dados[4]), dados[5]]

        arq.close()
    except:
        bicicletas = {}

    return bicicletas

def salvar_bicicletas(bicicletas):
    arq = open('bicicletas.txt', 'w')

    for idBicicleta in bicicletas:
        arq.write(str(idBicicleta) + ';')
        arq.write(bicicletas[idBicicleta][0] + ';')
        arq.write(bicicletas[idBicicleta][1] + ';')
        arq.write(bicicletas[idBicicleta][2] + ';')
        arq.write(str(bicicletas[idBicicleta][3]) + ';')
        arq.write(bicicletas[idBicicleta][4] + '\n')

    arq.close()


def validar_marca():
    marcaValida = False

    while marcaValida == False:
        marcaBicicleta = input('Informe a marca da bicicleta: ').strip()

        if marcaBicicleta == '':
            print('A marca da bicicleta não pode ficar em branco.')
        elif marcaBicicleta.isdigit():
            print('A marca não pode conter apenas números.')
        else:
            marcaValida = True

    return marcaBicicleta

def validar_modelo():
    modeloValido = False

    while modeloValido == False:
        modeloBicicleta = input('Informe o modelo da bicicleta: ').strip()

        if modeloBicicleta == '':
            print('O modelo da bicicleta não pode ficar em branco.')
        elif modeloBicicleta.isdigit():
            print('O modelo não pode conter apenas números.')
        else:
            modeloValido = True

    return modeloBicicleta

def validar_id(bicicletas):
    idValido = False

    while idValido == False:
        idBicicleta = input('Informe o ID da bicicleta: ')

        if idBicicleta == '':
            print('O ID não pode ficar em branco.')
        elif not idBicicleta.isdigit():
            print('O ID deve conter apenas números.')
        elif int(idBicicleta) in bicicletas and bicicletas[int(idBicicleta)][4] == 'Ativa':
            print('Esse ID já está cadastrado.')
        else:
            idBicicleta = int(idBicicleta)
            idValido = True

    return idBicicleta

def validar_valor():
    valorValido = False

    while valorValido == False:
        valorBicicleta = input('Informe o valor da diária da bicicleta: ')

        if valorBicicleta == '':
            print('O valor da diária não pode ficar em branco.')
        else:
            try:
                valorBicicleta = float(valorBicicleta)

                if valorBicicleta <= 0:
                    print('O valor da diária deve ser maior que zero.')
                else:
                    valorValido = True
            except ValueError:
                print('Informe apenas números para o valor da diária.')

    return valorBicicleta


def cadastrar_bicicleta(bicicletas):
    print('Cadastro das informações da BICICLETA:')
    print()

    marcaBicicleta = validar_marca()
    print()

    modeloBicicleta = validar_modelo()
    print()

    idBicicleta = validar_id(bicicletas)
    print()

    valorBicicleta = validar_valor()

    statusBicicleta = 'Disponível'

    bicicletas[idBicicleta] = [marcaBicicleta, modeloBicicleta, statusBicicleta, valorBicicleta, 'Ativa']

    salvar_bicicletas(bicicletas)

    print()
    print('BICICLETA CADASTRADA COM SUCESSO!')
    print()

    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

def exibir_bicicleta(bicicletas):
    print('Visualização das informações da BICICLETA')
    print()

    idBicicleta = int(input('Informe o ID da bicicleta: '))
    print()

    if idBicicleta in bicicletas and bicicletas[idBicicleta][4] == 'Ativa':
        print('BICICLETA ENCONTRADA!')

        print(f'''
        MARCA: {bicicletas[idBicicleta][0]}
        MODELO: {bicicletas[idBicicleta][1]}
        STATUS DA BICICLETA: {bicicletas[idBicicleta][2]}
        VALOR: R${bicicletas[idBicicleta][3]:.2f}
        ''')
    else:
        print('A bicicleta não está na lista de cadastro!')

    time.sleep(4)

def atualizar_bicicleta(bicicletas):
    os.system('cls')

    print('Atualização de dados da BICICLETA')
    print()

    idBicicleta = int(input('Informe o ID da bicicleta que deseja-se atualizar: '))
    print()

    if idBicicleta in bicicletas and bicicletas[idBicicleta][4] == 'Ativa':
        print('BICICLETA ENCONTRADA!')

        print(f'''
        MARCA: {bicicletas[idBicicleta][0]}
        MODELO: {bicicletas[idBicicleta][1]}
        STATUS DA BICICLETA: {bicicletas[idBicicleta][2]}
        VALOR: R${bicicletas[idBicicleta][3]:.2f}
        ''')

        print('Digite os novos dados:')
        print()

        novaMarca = validar_marca()
        print()

        novoModelo = validar_modelo()
        print()

        novoValor = validar_valor()

        bicicletas[idBicicleta] = [novaMarca, novoModelo, bicicletas[idBicicleta][2], novoValor, bicicletas[idBicicleta][4]]

        salvar_bicicletas(bicicletas)

        print()
        print('DADOS ATUALIZADOS COM SUCESSO!')
    else:
        print('A bicicleta não se encontra na lista de cadastro!')

    time.sleep(4)

def excluir_bicicleta(bicicletas, locacoes):
    print('Exclusão de dados da BICICLETA')
    print()

    idBicicleta = int(input('Informe o ID da bicicleta que deseja-se excluir: '))
    print()

    if idBicicleta in bicicletas and bicicletas[idBicicleta][4] == 'Ativa':
        print('BICICLETA ENCONTRADA!')
        print()

        bicicletaPossuiLocacao = False

        for idLocacao in locacoes:
            if locacoes[idLocacao][1] == idBicicleta and locacoes[idLocacao][7] == 'Ativa':
                bicicletaPossuiLocacao = True

        if bicicletaPossuiLocacao == True:
            print('Essa bicicleta possui uma locação ativa e não pode ser excluída.')
            time.sleep(2)
        else:
            resposta = input('Deseja realmente excluir essa bicicleta (s/n)? ').upper()
            print()

            if resposta == 'S':
                bicicletas[idBicicleta][4] = 'Inativa'

                salvar_bicicletas(bicicletas)

                print('BICICLETA EXCLUÍDA COM SUCESSO!')
                time.sleep(1)
            else:
                print('A BICICLETA NÃO FOI EXCLUÍDA.')
                input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')

    else:
        print('A bicicleta não está na lista de cadastro!')

    time.sleep(4)