
# Aqui importamos todos os módulos criados, para que possamos utilizar suas funções e métodos.
from menu import exibir_menu
from equipes import cadastrar_equipe, listar_equipes, atualizar_equipe, excluir_equipe
from pistas import cadastrar_pista, listar_pistas, atualizar_pista, excluir_pista
from corrida import simular_corrida
from dados_iniciais import carregar_dados_iniciais
# Fazemos a importação específicando o nome das funções para que possamos chamá-las diretamente, 
# sem precisar usar o nome do módulo como prefixo. Por exemplo, podemos chamar cadastrar_equipe() 
# diretamente, em vez de equipes.cadastrar_equipe().


def main():
    # O nosso código poderia estar fora de def main(), mas é uma boa prática colocar a 
    # execução do programa dentro de uma função main(). Isso ajuda a organizar o código 
    # e evita que ele seja executado automaticamente se este arquivo for importado como um módulo em outro lugar.

    # Listas que vao guardar os dados durante toda a execucao.
    equipes = []
    pistas = []
    # Preenche com os dados iniciais (3 equipes e 3 pistas).
    
    carregar_dados_iniciais(equipes, pistas)
    # Essa é uma função que preenche as listas de equipes e pistas com alguns dados iniciais, 
    # para que o usuário possa testar o programa sem precisar cadastrar tudo do zero.

    print("Bem-vindo ao Simulador de Corridas F1!")

    opcao = exibir_menu() 
    # Chama a função exibir_menu() para mostrar o menu e ler a opção do usuario. 
    # O valor retornado pela função é armazenado na variável opcao.
    while opcao != "0":
        if opcao == "1":
            cadastrar_equipe(equipes)
        elif opcao == "2":
            listar_equipes(equipes)
        elif opcao == "3":
            atualizar_equipe(equipes)
        elif opcao == "4":
            excluir_equipe(equipes)
        elif opcao == "5":
            cadastrar_pista(pistas)
        elif opcao == "6":
            listar_pistas(pistas)
        elif opcao == "7":
            atualizar_pista(pistas)
        elif opcao == "8":
            excluir_pista(pistas)
        elif opcao == "9":
            simular_corrida(equipes, pistas)
        else:
            print("Opcao invalida! Escolha um numero do menu.")
        opcao = exibir_menu()
        # Se o usuário digitar 0, o programa vai sair do loop e encerrar a execução. 

    print("")
    print("Programa encerrado. Ate a proxima corrida!")


main()
