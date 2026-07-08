import os
import time
from datetime import datetime

from clientes import (carregar_clientes, cadastrar_cliente, exibir_cliente, atualizar_cliente, excluir_cliente)
from bicicletas import (carregar_bicicletas, cadastrar_bicicleta, exibir_bicicleta, atualizar_bicicleta, excluir_bicicleta)
from locacoes import (carregar_locacoes, cadastrar_locacao, exibir_locacao, atualizar_locacao, excluir_locacao)
from relatorios import (listar_clientes, clientes_mes_nascimento, clientes_bicicleta_alugada, listar_bicicletas, bicicletas_faixa_preco, bicicletas_alugadas_mais_2_dias, listar_locacoes, locacoes_com_atraso, locacoes_sem_atraso_cliente_a)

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
[2] --> CLIENTES por mês de nascimento
[3] --> CLIENTES que possuem BICICLETA alugada
[4] --> LISTAR Bicicletas
[5] --> BICICLETAS por faixa de preço
[6] --> BICICLETAS alugadas por mais de 2 dias
[7] --> LISTAR Locações
[8] --> LOCAÇÕES com atraso
[9] --> LOCAÇÕES sem atrasos de CLIENTES que iniciam com a letra 'A'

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


clientes = carregar_clientes()
bicicletas = carregar_bicicletas()
locacoes = carregar_locacoes()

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
            cadastrar_cliente(clientes)
        elif opcaoMenuClientes == 2:
            exibir_cliente(clientes)
        elif opcaoMenuClientes == 3:
            atualizar_cliente(clientes)
        elif opcaoMenuClientes == 4:
            excluir_cliente(clientes, locacoes)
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
            cadastrar_bicicleta(bicicletas)
        elif opcaoMenuBicicletas == 2:
            exibir_bicicleta(bicicletas)
        elif opcaoMenuBicicletas == 3:
            atualizar_bicicleta(bicicletas)
        elif opcaoMenuBicicletas == 4:
            excluir_bicicleta(bicicletas, locacoes)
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
            cadastrar_locacao(locacoes, clientes, bicicletas)
        elif opcaoMenuLocacoes == 2:
            exibir_locacao(locacoes, clientes, bicicletas)
        elif opcaoMenuLocacoes == 3:
            atualizar_locacao(locacoes, clientes, bicicletas)
        elif opcaoMenuLocacoes == 4:
            excluir_locacao(locacoes, bicicletas)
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
            listar_clientes(clientes)
        elif opcaoMenuRelatorio == 2:
            clientes_mes_nascimento(clientes)
        elif opcaoMenuRelatorio == 3:
            clientes_bicicleta_alugada(clientes, bicicletas, locacoes)
        elif opcaoMenuRelatorio == 4:
            listar_bicicletas(bicicletas)
        elif opcaoMenuRelatorio == 5:
            bicicletas_faixa_preco(bicicletas)
        elif opcaoMenuRelatorio == 6:
            bicicletas_alugadas_mais_2_dias(clientes, bicicletas, locacoes)
        elif opcaoMenuRelatorio == 7:
            listar_locacoes(locacoes, clientes, bicicletas)
        elif opcaoMenuRelatorio == 8:
            locacoes_com_atraso(locacoes, clientes, bicicletas)
        elif opcaoMenuRelatorio == 9:
            locacoes_sem_atraso_cliente_a(locacoes, clientes, bicicletas)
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