# =============================================================
# MODULO: pistas.py
# =============================================================


from validacoes import ler_texto_obrigatorio, ler_numero_inteiro


def cadastrar_pista(pistas):
    print("")
    print("--- CADASTRAR PISTA ---")
    nome = ler_texto_obrigatorio("Nome da pista: ")
    print("Informe os tempos minimos e maximos de cada setor (em segundos).")
    s1_min = ler_numero_inteiro("Setor 1 - tempo minimo: ", 10, 120)
    s1_max = ler_numero_inteiro("Setor 1 - tempo maximo: ", s1_min, 120)
    s2_min = ler_numero_inteiro("Setor 2 - tempo minimo: ", 10, 120)
    s2_max = ler_numero_inteiro("Setor 2 - tempo maximo: ", s2_min, 120)
    s3_min = ler_numero_inteiro("Setor 3 - tempo minimo: ", 10, 120)
    s3_max = ler_numero_inteiro("Setor 3 - tempo maximo: ", s3_min, 120)
    pistas.append([nome, s1_min, s1_max, s2_min, s2_max, s3_min, s3_max]) 
    # Adiciona a nova pista na lista de pistas, como uma lista com os dados fornecidos pelo usuário. 
    print("Pista " + nome + " cadastrada com sucesso!")


def listar_pistas(pistas): 
    # Exibe a lista de pistas cadastradas, mostrando o nome e os tempos minimos e maximos de cada setor. 
    # Se nao houver nenhuma pista cadastrada, exibe uma mensagem informando isso.

    print("")
    print("--- PISTAS CADASTRADAS ---")
    if len(pistas) == 0: 
        # Verifica se a lista de pistas está vazia. 
        # Se estiver, exibe a mensagem "Nenhuma pista cadastrada ainda." e retorna da função, ou seja, não executa o restante do código que exibe as pistas.'
        print("Nenhuma pista cadastrada ainda.")
        return
    for i in range(len(pistas)): 
        # Percorre a lista de pistas usando um loop for, onde i é o índice de cada pista. 
        # Para cada pista, armazena os dados da pista na variável p, 
        # e exibe o nome da pista e os tempos minimos e maximos de cada setor formatados de maneira legível.

        p = pistas[i]
        print("[" + str(i + 1) + "] " + p[0])
        print("    Setor 1: " + str(p[1]) + "-" + str(p[2]) + "s | " +
              "Setor 2: " + str(p[3]) + "-" + str(p[4]) + "s | " +
              "Setor 3: " + str(p[5]) + "-" + str(p[6]) + "s")
        # str() é usado para converter os números em strings, para que possam ser concatenados com os outros textos. 
        # O resultado é uma exibição organizada dos dados de cada pista, facilitando a leitura e compreensão por parte do usuário.


def atualizar_pista(pistas):
    print("")
    print("--- ATUALIZAR PISTA ---")
    if len(pistas) == 0:
        print("Nenhuma pista para atualizar.")
        return
    listar_pistas(pistas) 
    # Chama a função listar_pistas() para mostrar as pistas cadastradas, 
    # para que o usuário possa escolher qual pista deseja atualizar. 
    # Isso é importante para que o usuário saiba quais opções estão disponíveis antes de fazer sua escolha.

    indice = ler_numero_inteiro("Numero da pista a atualizar: ", 1, len(pistas)) - 1 
    # Pede para o usuário digitar o número da pista que deseja atualizar, usando a função ler_numero_inteiro()
    #  para garantir que a entrada seja um número inteiro válido dentro do intervalo de pistas disponíveis. 
    # O valor retornado pela função é subtraído por 1 para obter o índice correto da pista na lista 
    # (já que a exibição das pistas começa em 1, mas os índices da lista começam em 0).    

    nome = ler_texto_obrigatorio("Novo nome: ")
    s1_min = ler_numero_inteiro("Setor 1 - tempo minimo: ", 10, 120)
    s1_max = ler_numero_inteiro("Setor 1 - tempo maximo: ", s1_min, 120) 
    # O tempo máximo do setor 1 deve ser maior ou igual ao tempo mínimo do setor 1, 
    # por isso o valor mínimo para s1_max é definido como s1_min. 
    # Isso garante que o usuário não possa inserir um tempo máximo que seja menor do que o tempo mínimo, 
    # mantendo a consistência dos dados da pista.

    s2_min = ler_numero_inteiro("Setor 2 - tempo minimo: ", 10, 120)
    s2_max = ler_numero_inteiro("Setor 2 - tempo maximo: ", s2_min, 120)
    s3_min = ler_numero_inteiro("Setor 3 - tempo minimo: ", 10, 120)
    s3_max = ler_numero_inteiro("Setor 3 - tempo maximo: ", s3_min, 120)
    pistas[indice] = [nome, s1_min, s1_max, s2_min, s2_max, s3_min, s3_max] 
    # Atualiza os dados da pista selecionada na lista de pistas, substituindo a lista antiga pelos novos dados fornecidos pelo usuário. 
    # O índice da pista a ser atualizada é determinado pela variável indice, que foi obtida a partir da escolha do usuário.

    print("Pista atualizada com sucesso!")


def excluir_pista(pistas):
    print("")
    print("--- EXCLUIR PISTA ---")
    if len(pistas) == 0:
        print("Nenhuma pista para excluir.")
        return
    listar_pistas(pistas)
    indice = ler_numero_inteiro("Numero da pista a excluir: ", 1, len(pistas)) - 1 
    #Esse -1 é necessário para ajustar o número da pista escolhido pelo usuário (que começa em 1) 
    # para o índice correto na lista (que começa em 0). Por exemplo, se o usuário escolher a pista número 1, 
    # o índice correspondente na lista será 0, e assim por diante.

    confirmacao = input("Confirma excluir " + pistas[indice][0] + "? (s/n): ") #
    if confirmacao == "s" or confirmacao == "S":
        nome_removido = pistas[indice][0] 
        # Armazena o nome da pista que está prestes a ser removida, para que possa ser usado 
        # na mensagem de confirmação após a exclusão. O nome da pista é obtido acessando 
        # a posição 0 da lista da pista selecionada (pistas[indice][0]).

        pistas.pop(indice) 
        # Remove a pista selecionada da lista de pistas usando o método pop(), 
        # que remove o elemento no índice especificado. O índice da pista a ser removida é determinado pela variável indice, 
        # que foi obtida a partir da escolha do usuário.
        
        print("Pista " + nome_removido + " excluida.")
    else:
        print("Exclusao cancelada.")
