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

            print()
            print('CLIENTE CADASTRADO COM SUCESSO!')
            time.sleep(2)
        elif opcaoMenuClientes == 2:
            print('Visualização das informações do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente: ')

            print()
            print('CLIENTE ENCONTRADO!')

            print('''
            NOME: Anny Karolliny de Oliveira Silva
            CPF: 111.111.111-11
            TELEFONE: (84) 98627-3833
            E-MAIL: anny.karolliny.121@ufrn.edu.br
            ''')

            time.sleep(4)
        elif opcaoMenuClientes == 3:
            print('Atualização de dados do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente que deseja-se atualizar: ')

            print()
            print('CLIENTE ENCONTRADO!')
          
            print('''
            NOME: Anny Karolliny de Oliveira Silva
            CPF: 111.111.111-11
            TELEFONE: (84) 98627-3833
            E-MAIL: anny.karolliny.121@ufrn.edu.br
            ''')

            novoNomeCliente = input('Informe o novo nome do cliente: ')
            novoCpfCliente = input('Informe o novo CPF do cliente: ')
            novoTelCliente = input('Informe o novo telefone do cliente: ')
            novoEmailCliente = input('Informe o novo e-mail do cliente: ')
   
            print()
            print('DADOS ATUALIZADOS COM SUCESSO!')

            print('''
            NOME: Anna Karla dos Santos Souza
            CPF: 222.222.222-22
            TELEFONE: (83) 99381-5092
            E-MAIL: anna.karla@aluno.uepb.edu.br
            ''')

            time.sleep(4)
        elif opcaoMenuClientes == 4:
            print('Exclusão de dados do CLIENTE')
            print()

            cpfCliente = input('Informe o CPF do cliente que deseja-se excluir: ')

            print()
            print('CLIENTE ENCONTRADO!')

            print('''
            NOME: Anny Karolliny de Oliveira Silva
            CPF: 111.111.111-11
            TELEFONE: (84) 98627-3833
            E-MAIL: anny.karolliny.121@ufrn.edu.br
            ''')

            print('CLIENTE EXCLUÍDO COM SUCESSO!')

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

            print()
            print('BICICLETA CADASTRADA COM SUCESSO!')
            time.sleep(2)
        elif opcaoMenuBicicletas == 2:
            print('Visualização das informações da BICICLETA')
            print()

            idBicicleta = input('Informe o ID da bicicleta: ')

            print()
            print('BICICLETA ENCONTRADA!')

            print('''
            MODELO: Mountain Bike (MTB)
            ID: 1
            STATUS: Disponível
            VALOR: 1.200
            ''')

            time.sleep(4)
        elif opcaoMenuBicicletas == 3:
            print('Atualização de dados da BICICLETA')
            print()

            idBicicleta = input('Informe o ID da bicicleta que deseja-se atualizar: ')

            print()
            print('BICICLETA ENCONTRADA!')
          
            print('''
            MODELO: Mountain Bike (MTB)
            ID: 1
            STATUS: Disponível
            VALOR: 1.200
            ''')

            novoModeloBicicleta = input('Informe o novo modelo da bicicleta: ')
            novoIdBicicleta = int(input('Informe o novo ID da bicicleta: '))
            novoStatusBicicleta = input('Informe o novo status da bicicleta: ')
            novoValorBicicleta = float(input('Informe o novo valor da bicicleta: '))
            print()

            print('DADOS ATUALIZADOS COM SUCESSO!')
            print('''
            MODELO: BMX
            ID: 2
            STATUS: Indisponível
            VALOR: 900
            ''')

            time.sleep(4)
        elif opcaoMenuBicicletas == 4:
            print('Exclusão de dados da BICICLETA')
            print()

            idBicicleta = input('Informe o ID da bicicleta que deseja-se excluir: ')

            print()
            print('BICICLETA ENCONTRADA!')

            print('''
            MODELO: Mountain Bike (MTB)
            ID: 1
            STATUS: Disponível
            VALOR: 1.200
            ''')

            print('BICICLETA EXCLUÍDA COM SUCESSO!')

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
            checkinLocacao = input('Informe a data e hora do check-in da locação: ')
            checkoutLocacao = input('Informe a data e hora do check-out da locação: ')
            atrasoLocacao = input('Se houve atraso, informe o tempo de atraso: ')
            valorLocacao = float(input('Informe o valor da locação: '))

            print()
            print('LOCAÇÃO CADASTRADA COM SUCESSO!')
            time.sleep(2)
        elif opcaoMenuLocacoes == 2:
            print('Visualização das informações da LOCAÇÃO')
            print()

            idLocacao = input('Informe o ID da locação: ')

            print()
            print('LOCAÇÃO ENCONTRADA!')

            print('''
            ID: 1
            CHECK-IN: 29/05/2026 13:00
            CHECK-OUT: 29/05/2026 15:30
            ATRASO: 0
            VALOR DA LOCAÇÃO: 37.50
            ''')

            time.sleep(4)
        elif opcaoMenuLocacoes == 3:
            print('Atualização de dados da LOCAÇÃO')
            print()

            idLocacao = input('Informe o ID da locação que deseja-se atualizar: ')

            print()
            print('LOCAÇÃO ENCONTRADA!')
          
            print('''
            ID: 1
            CHECK-IN: 29/05/2026 13:00
            CHECK-OUT: 29/05/2026 15:30
            ATRASO: 0
            VALOR DA LOCAÇÃO: 37.50
            ''')

            novoIdLocacao = int(input('Informe o novo ID da locação: '))
            novoCheckInLocacao = input('Informe a nova data e hora do check-in da locação: ')
            novoCheckOutLocacao = input('Informe a nova data e hora do check-out da locação: ')
            novoAtrasoLocacao = input('Se houve atraso, informe o novo tempo de atraso: ')
            novoValorLocacao = float(input('Informe o novo valor da locação: '))
            print()

            print('DADOS ATUALIZADOS COM SUCESSO!')
            print('''
            ID: 2
            CHECK-IN: 30/05/2026 13:00
            CHECK-OUT: 30/05/2026 14:00
            ATRASO: 0
            VALOR DA LOCAÇÃO: 15.00
            ''')

            time.sleep(4)
        elif opcaoMenuLocacoes == 4:
            print('Exclusão de dados da LOCAÇÃO')
            print()

            idLocacao = input('Informe o ID da locação que deseja-se excluir: ')

            print()
            print('LOCAÇÃO ENCONTRADA!')

            print('''
            ID: 1
            CHECK-IN: 29/05/2026 13:00
            CHECK-OUT: 29/05/2026 15:30
            ATRASO: 0
            VALOR DA LOCAÇÃO: 37.50
            ''')

            print('LOCAÇÃO EXCLUÍDA COM SUCESSO!')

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

            print('''
            NOME: Anny Karolliny de Oliveira Silva
            CPF: 111.111.111-11
            TELEFONE: (84) 98627-3833
            E-MAIL: anny.karolliny.121@ufrn.edu.br
            ''')

            print('''
            NOME: Vitória Régia de Oliveira Silva
            CPF: 222.222.222-22
            TELEFONE: (84) 99999-9999
            E-MAIL: vit.regia@gmail.com
            ''')

            time.sleep(4)
        elif opcaoMenuRelatorio == 2:
            print('LISTAGEM DE TODAS AS BICICLETAS: ')

            print('''
            MODELO: Mountain Bike (MTB)
            ID: 1
            STATUS: Disponível
            VALOR: 1.200
            ''')

            print('''
            MODELO: Bicicleta Urbana
            ID: 2
            STATUS: Disponível
            VALOR: 2.000
            ''')

            time.sleep(4)
        elif opcaoMenuRelatorio == 3:
            print('LISTAGEM DE TODAS AS LOCAÇÕES: ')

            print('''
            ID: 1
            CHECK-IN: 29/05/2026 13:00
            CHECK-OUT: 29/05/2026 15:30
            ATRASO: 0
            VALOR DA LOCAÇÃO: 30.00
            ''')

            print('''
            ID: 2
            CHECK-IN: 31/05/2026 13:30
            CHECK-OUT: 31/05/2026 15:00
            ATRASO: 0
            VALOR DA LOCAÇÃO: 22.50
            ''')

            time.sleep(4)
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
print('Até à próxima!')