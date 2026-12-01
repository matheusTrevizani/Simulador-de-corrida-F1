# =============================================================
# MODULO: menu.py
# =============================================================
# Funcao responsavel apenas por mostrar o menu e ler a opcao.
# Nao contem nenhuma logica mirabolante.
# =============================================================


def exibir_menu(): 
    # Exibe o menu de opcoes para o usuario e retorna a opcao escolhida.
    # Esta funcao e chamada no main.py para mostrar o menu a cada iteracao do loop principal, 
    # e o valor retornado por esta funcao e armazenado na variavel opcao, que e usada para determinar 
    # qual acao o programa deve executar com base na escolha do usuario.

    print("")
    print("========================================")
    print("       SIMULADOR DE CORRIDAS F1")
    print("========================================")
    print("[1] Cadastrar equipe")
    print("[2] Listar equipes")
    print("[3] Atualizar equipe")
    print("[4] Excluir equipe")
    print("----------------------------------------")
    print("[5] Cadastrar pista")
    print("[6] Listar pistas")
    print("[7] Atualizar pista")
    print("[8] Excluir pista")
    print("----------------------------------------")
    print("[9] Simular corrida")
    print("[0] Sair")
    print("========================================")
    opcao = input("Escolha uma opcao: ")         
    return opcao
