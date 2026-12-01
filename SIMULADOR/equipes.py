# =============================================================
# MODULO: equipes.py
# =============================================================

from validacoes import ler_texto_obrigatorio, ler_numero_inteiro


def cadastrar_equipe(equipes):
    print("")
    print("--- CADASTRAR EQUIPE ---")
    marca = ler_texto_obrigatorio("Marca da equipe: ")
    piloto1 = ler_texto_obrigatorio("Nome do piloto 1: ")
    piloto2 = ler_texto_obrigatorio("Nome do piloto 2: ")
    equipes.append([marca, piloto1, piloto2]) 
    # Adiciona a nova equipe na lista de equipes, como uma lista com os dados fornecidos pelo usuário.
    print("Equipe " + marca + " cadastrada com sucesso!")


def listar_equipes(equipes): 
    # Exibe a lista de equipes cadastradas, mostrando a marca e os nomes dos pilotos.
    print("")
    print("--- EQUIPES CADASTRADAS ---")
    if len(equipes) == 0:
        print("Nenhuma equipe cadastrada ainda.")
        return 
        # Sem esse return, o código continuaria executando e tentaria exibir as equipes, 
        # mesmo que a lista esteja vazia, o que poderia causar erros ou exibir informações confusas para o usuário. 
        # O return garante que a função seja encerrada imediatamente após informar que não há equipes cadastradas, 
        # evitando qualquer tentativa de acessar ou exibir dados inexistentes.
    for i in range(len(equipes)):
        print("[" + str(i + 1) + "] " + equipes[i][0] +
              " - Pilotos: " + equipes[i][1] + " e " + equipes[i][2])
        # O for in range(len(equipes)) percorre a lista de equipes usando um loop for, onde i é o índice de cada equipe.


def atualizar_equipe(equipes): 
    # Permite atualizar os dados de uma equipe existente, escolhida pelo usuário através do número exibido na lista. 
    # O usuário pode alterar a marca e os nomes dos pilotos. Se não houver equipes cadastradas, exibe uma mensagem informando isso.

    print("")
    print("--- ATUALIZAR EQUIPE ---")
    if len(equipes) == 0:
        print("Nenhuma equipe para atualizar.")
        return 
    listar_equipes(equipes)
    # A função acima mostra as equipes cadastradas, para que o usuário possa escolher qual equipe deseja atualizar. 
    # Isso é importante para que o usuário saiba quais opções estão disponíveis antes de fazer sua escolha.

    indice = ler_numero_inteiro("Numero da equipe a atualizar: ", 1, len(equipes)) - 1
    marca = ler_texto_obrigatorio("Nova marca: ")
    piloto1 = ler_texto_obrigatorio("Novo piloto 1: ")
    piloto2 = ler_texto_obrigatorio("Novo piloto 2: ")
    equipes[indice] = [marca, piloto1, piloto2]
    print("Equipe atualizada com sucesso!")


def excluir_equipe(equipes):
    print("")
    print("--- EXCLUIR EQUIPE ---")
    if len(equipes) == 0:
        print("Nenhuma equipe para excluir.")
        return
    listar_equipes(equipes)
    indice = ler_numero_inteiro("Numero da equipe a excluir: ", 1, len(equipes)) - 1
    confirmacao = input("Confirma excluir " + equipes[indice][0] + "? (s/n): ")
    if confirmacao == "s" or confirmacao == "S":
        nome_removido = equipes[indice][0]
        equipes.pop(indice)
        print("Equipe " + nome_removido + " excluida.")
    else:
        print("Exclusao cancelada.")