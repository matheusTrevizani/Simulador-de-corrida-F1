# =============================================================
# MODULO: validacoes.py
# =============================================================
# Funcoes utilitarias para validar entradas do usuario.
# Estas funcoes sao reaproveitadas em varios outros arquivos.
# =============================================================


def ler_texto_obrigatorio(mensagem):
    # Essa validação é usada para garantir que o usuário não deixe um campo em branco. A função recebe uma mensagem como parâmetro, que é exibida para o usuário. O usuário deve digitar um texto, e a feunção verifica se o texto tem pelo menos um caractere. Se o usuário deixar o campo vazio, a função exibe uma mensagem de erro e pede para digitar novamente, até que um texto válido seja fornecido. O texto digitado pelo usuário é retornado pela função.
    texto = input(mensagem) 
    while len(texto) == 0:
        print("Erro: este campo nao pode ficar vazio.")
        texto = input(mensagem)
    return texto


def ler_numero_inteiro(mensagem, minimo, maximo):
    # Pede um numero inteiro dentro de um intervalo.
    valor = input(mensagem)
    while not valor.isdigit() or int(valor) < minimo or int(valor) > maximo:
        print("Erro: digite um numero entre " + str(minimo) + " e " + str(maximo) + ".") # O valor mínimo e máximo são convertidos para string usando str() para que possam ser concatenados com a mensagem de erro. Esse valores serão obtidos quando a função for chamada, e podem variar dependendo do contexto em que a função é usada.
        valor = input(mensagem)
    return int(valor)