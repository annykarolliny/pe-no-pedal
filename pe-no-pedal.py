import os
import time

menuPrincipal = '''
--------------------------------------
|        LOCADORA - PÉ NO PEDAL      |
--------------------------------------

[1] --> Módulo CLIENTES
[2] --> Módulo BICICLETAS
[3] --> Módulo LOCAÇÕES
[4] --> Módulo RELATÓRIO
[5] --> Módulo INFORMAÇÕES
                      
[0] SAIR                               
'''

menuClientes = '''
-------------------------------
|        MÓDULO CLIENTES      |
-------------------------------

[1] --> CADASTRAR cliente
[2] --> EXIBIR dados do cliente
[3] --> ATUALIZAR dados do cliente
[4] --> EXCLUIR cliente

[0] RETORNAR AO MENU PRINCIPAL
'''

menuBicicletas = '''
---------------------------------
|        MÓDULO BICICLETAS      |
---------------------------------

[1] --> CADASTRAR bicicleta
[2] --> EXIBIR dados da bicicleta
[3] --> ATUALIZAR dados da bicicleta
[4] --> EXCLUIR bicicleta

[0] RETORNAR AO MENU PRINCIPAL
'''

menuLocacoes = '''
-------------------------------
|        MÓDULO LOCAÇÕES      |
-------------------------------

[1] --> CADASTRAR locação
[2] --> EXIBIR dados da locação
[3] --> ATUALIZAR dados da locação
[4] --> EXCLUIR locação

[0] RETORNAR AO MENU PRINCIPAL
'''

menuRelatorios = '''
---------------------------------
|        MÓDULO RELATÓRIO       |
---------------------------------

[1] --> LISTAR Clientes
[2] --> LISTAR Bicicletas
[3] --> LISTAR Locações

[0] RETORNAR AO MENU PRINCIPAL
'''

informacoes = '''
-------------------------------------------------------
|                  MÓDULO INFORMAÇÕES                 |
-------------------------------------------------------

>> Esse é o módulo que contém as informações do projeto.

  *SISTEMA DE GESTÃO PARA UMA LOCADORA DE BICICLETAS*
Equipe de desenvolvimento: Anny Karolliny @annykarolliny

Este projeto foi desenvolvido como trabalho acadêmico
para a disciplina de Algoritmos e Lógica de Programação.
O uso é restrito aos avaliadores e autores do projeto.
'''

clientes = {}

try:
    arq = open('clientes.txt', 'r')

    for linha in arq:
        dados = linha.strip().split(';')
        clientes[dados[0]] = [dados[1], dados[2], dados[3]]

    arq.close()
except:
    clientes = {}


bicicletas = {}

try:
    arq = open('bicicletas.txt', 'r')

    for linha in arq:
        dados = linha.strip().split(';')
        bicicletas[int(dados[0])] = [dados[1], dados[2], float(dados[3])]

    arq.close()
except:
    bicicletas = {}


locacoes = {}

try:
    arq = open('locacoes.txt', 'r')

    for linha in arq:
        dados = linha.strip().split(';')
        locacoes[int(dados[0])] = [dados[1], dados[2], int(dados[3]), float(dados[4])]

    arq.close()
except:
    locacoes = {}

print(menuPrincipal)

opcaoMenuPrincipal = int(input('Informe a opção desejada: '))

while opcaoMenuPrincipal != 0:
    if opcaoMenuPrincipal == 1:
        os.system('cls')
        print('Você está no módulo CLIENTES.')
        print(menuClientes)

        opcaoMenuClientes = int(input('Informe a opção desejada: '))
        os.system('cls')

        if opcaoMenuClientes == 1:
            print('Cadastro das informações do CLIENTE')
            print()

            nomeCliente = input('Informe o nome do cliente: ')
            cpfCliente = input('Informe o CPF do cliente: ')
            telCliente = input('Informe o telefone do cliente: ')
            emailCliente = input('Informe o e-mail do cliente: ')

            clientes[cpfCliente] = [nomeCliente, telCliente, emailCliente]

            arq = open('clientes.txt', 'w')

            for cpf in clientes:
                arq.write(cpf + ';')
                arq.write(clientes[cpf][0] + ';')
                arq.write(clientes[cpf][1] + ';')
                arq.write(clientes[cpf][2] + '\n')

            arq.close()

            print()
            print('CLIENTE CADASTRADO COM SUCESSO!')
            print()

            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuClientes == 2:
            print('Visualização das informações do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente: ')
            print()

            if cpfCliente in clientes:
                print('CLIENTE ENCONTRADO!')

                print(f'''
                NOME: {clientes[cpfCliente][0]}
                TELEFONE: {clientes[cpfCliente][1]}
                E-MAIL: {clientes[cpfCliente][2]}
                ''')
            else:
                print('O cliente não está na lista de cadastro!')

            time.sleep(4)
        elif opcaoMenuClientes == 3:
            print('Atualização de dados do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente que deseja-se atualizar: ')
            print()

            if cpfCliente in clientes:
                print('CLIENTE ENCONTRADO!')

                print(f'''
                NOME: {clientes[cpfCliente][0]}
                TELEFONE: {clientes[cpfCliente][1]}
                E-MAIL: {clientes[cpfCliente][2]}
                ''')

                novoNomeCliente = input('Informe o novo nome do cliente: ')
                novoTelCliente = input('Informe o novo telefone do cliente: ')
                novoEmailCliente = input('Informe o novo e-mail do cliente: ')

                clientes[cpfCliente] = [novoNomeCliente, novoTelCliente, novoEmailCliente]

                arq = open('clientes.txt', 'w')

                for cpf in clientes:
                    arq.write(cpf + ';')
                    arq.write(clientes[cpf][0] + ';')
                    arq.write(clientes[cpf][1] + ';')
                    arq.write(clientes[cpf][2] + '\n')

                arq.close()

                print()
                print('DADOS ATUALIZADOS COM SUCESSO!')
            else:
                print('O cliente não existe na lista de cadastro!')

            time.sleep(4)
        elif opcaoMenuClientes == 4:
            print('Exclusão de dados do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente que deseja-se excluir: ')
            print()

            if cpfCliente in clientes:
                print('CLIENTE ENCONTRADO!')
                print()

                resposta = input('Deseja realmente excluir esse cliente (s/n)? ').upper()
                print()

                if resposta == 'S':
                    del clientes[cpfCliente]

                    arq = open('clientes.txt', 'w')

                    for cpf in clientes:
                        arq.write(cpf + ';')
                        arq.write(clientes[cpf][0] + ';')
                        arq.write(clientes[cpf][1] + ';')
                        arq.write(clientes[cpf][2] + '\n')

                    arq.close()

                    print('CLIENTE EXCLUÍDO COM SUCESSO!')
                    time.sleep(1)
                else:
                    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
            else:
                print('O cliente não está presente na lista de cadastro!')
                time.sleep(2)       
        elif opcaoMenuClientes == 0:
            print('Retornando ao MENU PRINCIPAL...')
            time.sleep(1)
        else:
            print('Opção inválida!')
            time.sleep(2)

    elif opcaoMenuPrincipal == 2:
        os.system('cls')
        print('Você está no módulo BICICLETAS.')
        print(menuBicicletas)

        opcaoMenuBicicletas = int(input('Informe a opção desejada: '))
        os.system('cls')

        if opcaoMenuBicicletas == 1:
            print('Cadastro das informações da BICICLETA: ')
            print()

            modeloBicicleta = input('Informe o modelo da bicicleta: ')
            idBicicleta = int(input('Informe o ID da bicicleta: '))
            statusBicicleta = input('Informe o status da bicicleta: ')
            valorBicicleta = float(input('Informe o valor da bicicleta: '))

            bicicletas[idBicicleta] = [modeloBicicleta, statusBicicleta, valorBicicleta]

            arq = open('bicicletas.txt', 'w')

            for idBicicleta in bicicletas:
                arq.write(str(idBicicleta) + ';')
                arq.write(bicicletas[idBicicleta][0] + ';')
                arq.write(bicicletas[idBicicleta][1] + ';')
                arq.write(str(bicicletas[idBicicleta][2]) + '\n')

            arq.close()

            print()
            print('BICICLETA CADASTRADA COM SUCESSO!')
            print()

            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuBicicletas == 2:
            print('Visualização das informações da BICICLETA')
            print()

            idBicicleta = int(input('Informe o ID da bicicleta: '))
            print()

            if idBicicleta in bicicletas:
                print('BICICLETA ENCONTRADA!')

                print(f'''
                MODELO: {bicicletas[idBicicleta][0]}
                STATUS DA BICICLETA: {bicicletas[idBicicleta][1]}
                VALOR: {bicicletas[idBicicleta][2]}
                ''')
            else:
                print('A bicicleta não está na lista de cadastro!')

            time.sleep(4)
        elif opcaoMenuBicicletas == 3:
            print('Atualização de dados da BICICLETA')
            print()

            idBicicleta = int(input('Informe o ID da bicicleta que deseja-se atualizar: '))

            if idBicicleta in bicicletas:
                print('BICICLETA ENCONTRADA!')

                print(f'''
                MODELO: {bicicletas[idBicicleta][0]}
                STATUS DA BICICLETA: {bicicletas[idBicicleta][1]}
                VALOR: {bicicletas[idBicicleta][2]}
                ''')

                novoModeloBicicleta = input('Informe o novo modelo da bicicleta: ')
                novoStatusBicicleta = input('Informe o novo status da bicicleta: ')
                novoValorBicicleta = float(input('Informe o novo valor da bicicleta: '))

                bicicletas[idBicicleta] = [novoModeloBicicleta, novoStatusBicicleta, novoValorBicicleta]

                arq = open('bicicletas.txt', 'w')

                for idBicicleta in bicicletas:
                    arq.write(str(idBicicleta) + ';')
                    arq.write(bicicletas[idBicicleta][0] + ';')
                    arq.write(bicicletas[idBicicleta][1] + ';')
                    arq.write(str(bicicletas[idBicicleta][2]) + '\n')

                arq.close()

                print()
                print('DADOS ATUALIZADOS COM SUCESSO!')
            else:
                print('A bicicleta não se encontra na lista de cadastro!')

                time.sleep(4)
        elif opcaoMenuBicicletas == 4:
            print('Exclusão de dados da BICICLETA')
            print()

            idBicicleta = int(input('Informe o ID da bicicleta que deseja-se excluir: '))
            print()

            if idBicicleta in bicicletas:
                print('BICICLETA ENCONTRADA!')
                print()

                resposta = input('Deseja realmente excluir essa bicicleta (s/n)? ').upper()
                print()

                if resposta == 'S':
                    del bicicletas[idBicicleta]

                    arq = open('bicicletas.txt', 'w')

                    for idBicicleta in bicicletas:
                        arq.write(str(idBicicleta) + ';')
                        arq.write(bicicletas[idBicicleta][0] + ';')
                        arq.write(bicicletas[idBicicleta][1] + ';')
                        arq.write(str(bicicletas[idBicicleta][2]) + '\n')

                    arq.close()

                    print('BICICLETA EXCLUÍDA COM SUCESSO!')
                    time.sleep(1)
                else:
                    print('A BICICLETA NÃO FOI EXCLUÍDA E CONTINUA NA LISTA DE CADASTRO.')
                    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
            else:
                print('A bicicleta não está na lista de cadastro!')
                time.sleep(2)
        elif opcaoMenuBicicletas == 0:
            print('Retornando ao MENU PRINCIPAL...')
            time.sleep(1)
        else:
            print('Opção inválida!')

            time.sleep(2)

    elif opcaoMenuPrincipal == 3:
        os.system('cls')
        print('Você está no módulo LOCAÇÕES.')
        print(menuLocacoes)

        opcaoMenuLocacoes = int(input('Informe a opção desejada: '))
        os.system('cls')

        if opcaoMenuLocacoes == 1:
            print('Cadastro das informações da LOCAÇÃO: ')
            print()

            idLocacao = int(input('Informe o ID da locação: '))
            checkinLocacao = input('Informe a data e hora do check-in da locação (dd/mm/aaaa hh:mm): ')
            checkoutLocacao = input('Informe a data e hora do check-out da locação (dd/mm/aaaa hh:mm): ')
            atrasoLocacao = int(input('Informe o tempo de atraso em minutos: '))
            valorLocacao = float(input('Informe o valor da locação: '))

            locacoes[idLocacao] = [checkinLocacao, checkoutLocacao, atrasoLocacao, valorLocacao]

            arq = open('locacoes.txt', 'w')

            for idLocacao in locacoes:
                arq.write(str(idLocacao) + ';')
                arq.write(locacoes[idLocacao][0] + ';')
                arq.write(locacoes[idLocacao][1] + ';')
                arq.write(str(locacoes[idLocacao][2]) + ';')
                arq.write(str(locacoes[idLocacao][3]) + '\n')

            arq.close()

            print()
            print('LOCAÇÃO CADASTRADA COM SUCESSO!')
            print()

            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuLocacoes == 2:
            print('Visualização das informações da LOCAÇÃO')
            print()

            idLocacao = int(input('Informe o ID da locação: '))
            print()

            if idLocacao in locacoes:
                print('LOCAÇÃO ENCONTRADA!')

                print(f'''
                CHECK-IN DA LOCAÇÃO: {locacoes[idLocacao][0]}
                CHECK-OUT DA LOCAÇÃO: {locacoes[idLocacao][1]}
                ATRASO: {locacoes[idLocacao][2]} minutos
                VALOR DA LOCAÇÃO: {locacoes[idLocacao][3]}
                ''')
            else:
                print('A locação não está na lista de cadastro!')

            time.sleep(4)
        elif opcaoMenuLocacoes == 3:
            print('Atualização de dados da LOCAÇÃO')
            print()

            idLocacao = int(input('Informe o ID da locação que deseja-se atualizar: '))
            print()

            if idLocacao in locacoes:
                print('LOCAÇÃO ENCONTRADA!')

                print(f'''
                CHECK-IN DA LOCAÇÃO: {locacoes[idLocacao][0]}
                CHECK-OUT DA LOCAÇÃO: {locacoes[idLocacao][1]}
                ATRASO: {locacoes[idLocacao][2]} minutos
                VALOR DA LOCAÇÃO: {locacoes[idLocacao][3]}
                ''')

                novoCheckInLocacao = input('Informe a nova data e hora do check-in da locação: ')
                novoCheckOutLocacao = input('Informe a nova data e hora do check-out da locação: ')
                novoAtrasoLocacao = input('Se houve atraso, informe o novo tempo de atraso: ')
                novoValorLocacao = float(input('Informe o novo valor da locação: '))
                
                locacoes[idLocacao] = [novoCheckInLocacao, novoCheckOutLocacao, novoAtrasoLocacao, novoValorLocacao]

                arq = open('locacoes.txt', 'w')

                for idLocacao in locacoes:
                    arq.write(str(idLocacao) + ';')
                    arq.write(locacoes[idLocacao][0] + ';')
                    arq.write(locacoes[idLocacao][1] + ';')
                    arq.write(str(locacoes[idLocacao][2]) + ';')
                    arq.write(str(locacoes[idLocacao][3]) + '\n')

                arq.close()

                print()
                print('DADOS ATUALIZADOS COM SUCESSO!')
            else:
                print('A locação não está na lista de cadastro!')

            time.sleep(4)
        elif opcaoMenuLocacoes == 4:
            print('Exclusão de dados da LOCAÇÃO')
            print()

            idLocacao = int(input('Informe o ID da locação que deseja-se excluir: '))
            print()

            if idLocacao in locacoes:
                print('LOCAÇÃO ENCONTRADA!')
                print()

                resposta = input('Deseja realmente excluir essa locação (s/n)? ').upper()
                print()

                if resposta == 'S':
                    del locacoes[idLocacao]

                    arq = open('locacoes.txt', 'w')

                    for idLocacao in locacoes:
                        arq.write(str(idLocacao) + ';')
                        arq.write(locacoes[idLocacao][0] + ';')
                        arq.write(locacoes[idLocacao][1] + ';')
                        arq.write(str(locacoes[idLocacao][2]) + ';')
                        arq.write(str(locacoes[idLocacao][3]) + '\n')

                    arq.close()

                    print('LOCAÇÃO EXCLUÍDA COM SUCESSO!')
                    time.sleep(1)
                else:
                    print('A LOCAÇÃO NÃO FOI EXCLUÍDA E CONTINUA NA LISTA DE CADASTRO.')
                    input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
            else:
                print('A locação não existe na lista de cadastro!')
                time.sleep(2)
        elif opcaoMenuLocacoes == 0:
            print('Retornando ao MENU PRINCIPAL...')
            time.sleep(1)
        else:
            print('Opção inválida!')

            time.sleep(2)

    elif opcaoMenuPrincipal == 4:
        os.system('cls')
        print('Você está no módulo RELATÓRIO.')
        print(menuRelatorios)

        opcaoMenuRelatorio = int(input('Informe a opção desejada: '))
        os.system('cls')

        if opcaoMenuRelatorio == 1:
            print('LISTAGEM DE TODOS OS CLIENTES: ')

            for cpfCliente in clientes:
                print(f'''
                NOME: {clientes[cpfCliente][0]}
                TELEFONE: {clientes[cpfCliente][1]}
                E-MAIL: {clientes[cpfCliente][2]}
                ''')
            
            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuRelatorio == 2:
            print('LISTAGEM DE TODAS AS BICICLETAS: ')

            for idBicicleta in bicicletas:
                print(f'''
                MODELO: {bicicletas[idBicicleta][0]}
                STATUS DA BICICLETA: {bicicletas[idBicicleta][1]}
                VALOR: {bicicletas[idBicicleta][2]}
                ''')
            
            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuRelatorio == 3:
            print('LISTAGEM DE TODAS AS LOCAÇÕES: ')

            for idLocacao in locacoes:
                print(f'''
                CHECK-IN DA LOCAÇÃO: {locacoes[idLocacao][0]}
                CHECK-OUT DA LOCAÇÃO: {locacoes[idLocacao][1]}
                ATRASO: {locacoes[idLocacao][2]} minutos
                VALOR DA LOCAÇÃO: {locacoes[idLocacao][3]}
                ''')

            input('Pressione <ENTER> para retornar ao MENU PRINCIPAL...')
        elif opcaoMenuRelatorio == 0:
            print('Retornando ao MENU PRINCIPAL...')
            time.sleep(1)
        else:
            print('Opção inválida!')

            time.sleep(2)

    elif opcaoMenuPrincipal == 5:
        os.system('cls')
        print('Você está no módulo INFORMAÇÕES.')
        print(informacoes)

        time.sleep(4)

    else:
        os.system('cls')
        print('Opção inválida!')

        time.sleep(2)

    os.system('cls')
    print(menuPrincipal)
    opcaoMenuPrincipal = int(input('Informe a opção desejada: '))

print()
print('Até à próxima! Agradecemos por utilizar o nosso sistema PÉ NO PEDAL.')