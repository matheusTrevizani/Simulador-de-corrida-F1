# =============================================================
# MODULO: corrida.py
# =============================================================
# Toda a logica de simulacao: sorteio de clima, escolha de pneu,
# calculo de tempos e execucao da corrida volta a volta.
# =============================================================

import random 
# O modulo random e usado para sortear o clima, gerar os tempos de cada setor e a variacao aleatoria, 
# e para calcular a penalidade quando o pneu escolhido nao e o ideal para o clima.

import math
# O modulo math e usado para calcular o tempo total da volta, formatar o tempo total da corrida, 
# e para arredondar os tempos de cada setor e a variacao aleatoria.

from validacoes import ler_numero_inteiro
from pistas import listar_pistas


# Constantes da corrida. Ou seja, dados já definidos que não serão alterados pelo usuário.
CLIMAS = ["Seco", "Nublado", "Chuva Leve", "Chuva Intensa"]
PNEUS = ["Macio", "Medio", "Duro", "Intermediario", "Chuva"]


def sortear_clima():
    return random.choice(CLIMAS)
    # A função random.choice() é usada para escolher aleatoriamente um elemento da lista CLIMAS, 
    # que contém os tipos de clima possíveis para a corrida.


def pneu_correto_para_clima(pneu, clima):
    # Retorna True se a combinacao pneu + clima e correta.
    if clima == "Seco":
        if pneu == "Macio" or pneu == "Medio" or pneu == "Duro":
            return True
    if clima == "Nublado":
        if pneu == "Medio" or pneu == "Duro" or pneu == "Intermediario":
            return True
    if clima == "Chuva Leve":
        if pneu == "Intermediario":
            return True
    if clima == "Chuva Intensa":
        if pneu == "Chuva":
            return True
    return False


def calcular_penalidade(pneu, clima):
    # Retorna quantos segundos somar no tempo de volta quando o pneu nao e o ideal para o clima.

    if pneu_correto_para_clima(pneu, clima):
        return 0
    if clima == "Seco":
        if pneu == "Intermediario":
            return 6
        if pneu == "Chuva":
            return 10
    if clima == "Nublado":
        if pneu == "Chuva":
            return 8
    if clima == "Chuva Leve":
        if pneu == "Macio":
            return 8
        if pneu == "Medio":
            return 5
        if pneu == "Duro":
            return 3
        if pneu == "Chuva":
            return 4
    if clima == "Chuva Intensa":
        if pneu == "Macio":
            return 12
        if pneu == "Medio":
            return 10
        if pneu == "Duro":
            return 9
        if pneu == "Intermediario":
            return 6
    return 5


def escolher_piloto_da_equipe(equipe):
    # Pergunta qual dos 2 pilotos da equipe vai correr.
    print("")
    print("Equipe " + equipe[0] + " - escolha qual piloto vai correr:")
    print("[1] " + equipe[1])
    print("[2] " + equipe[2])
    opcao = ler_numero_inteiro("Opcao: ", 1, 2)
    return equipe[opcao]


def escolher_pneu(marca, piloto, clima):
    # Mostra a lista de pneus e o usuario escolhe um.
    print("")
    print("Escolha o pneu para " + marca + " (Piloto: " + piloto + ")")
    print("Clima atual: " + clima)
    for i in range(len(PNEUS)):
        print("[" + str(i + 1) + "] " + PNEUS[i])
    indice = ler_numero_inteiro("Opcao: ", 1, len(PNEUS)) - 1
    return PNEUS[indice] 
    # Retorna o pneu escolhido pelo usuário, que é obtido a partir do índice selecionado
    # na lista de pneus PNEUS. O índice é ajustado subtraindo 1, porque a lista é indexada a partir de 0, 
    # enquanto as opções exibidas para o usuário começam a partir de 1. Assim, se o usuário escolher 
    # a opção 1, o índice será 0, correspondendo ao primeiro elemento da lista PNEUS, e assim por diante para as outras opções.


def calcular_tempo_volta(pista, pneu, clima):
    # Formula: setor1 + setor2 + setor3 + penalidade + variacao
    s1 = random.uniform(pista[1], pista[2])
    s2 = random.uniform(pista[3], pista[4])
    s3 = random.uniform(pista[5], pista[6])
    # A função random.uniform(a, b) é usada para gerar um número aleatório de 
    # ponto flutuante entre os valores a e b, onde a é o tempo mínimo do setor e b é o tempo máximo do setor, 
    # conforme definido na lista de pistas. Isso simula a variação natural dos tempos de cada setor durante a corrida, 
    # tornando a simulação mais realista e imprevisível.

    penalidade = calcular_penalidade(pneu, clima)
    # A penalidade é calculada com base no pneu escolhido e no clima atual, usando a função calcular_penalidade(). 
    # Essa penalidade é adicionada ao tempo total da volta para refletir as consequências de 
    # escolher um pneu inadequado para as condições climáticas.

    variacao = random.uniform(-0.5, 0.5)
    # A variacao aleatoria de -0.5 a 0.5 segundos é adicionada para simular as pequenas diferenças que 
    # podem ocorrer em cada volta, como erros do piloto, condições da pista, ou outros fatores imprevisíveis. 
    # Isso torna a simulação mais dinâmica e realista, evitando que os tempos sejam sempre os mesmos para as mesmas condições.

    tempo = s1 + s2 + s3 + penalidade + variacao
    return tempo


def formatar_tempo(segundos):
    # Transforma 100.5 segundos em "1:40.5" (minuto:segundo).
    minutos = math.floor(segundos / 60)
    # A função math.floor() é usada para arredondar o número de minutos para baixo, garantindo que o valor seja um número inteiro. 
    # Isso é necessário porque os minutos devem ser representados como um número inteiro na formatação do tempo, 
    # enquanto os segundos podem incluir uma parte decimal para representar frações de segundo. Por exemplo, 
    # se o tempo total for 100.5 segundos, a divisão por 60 resultará em aproximadamente 1.675 minutos, 
    # e a função math.floor() arredondará isso para 1 minuto, enquanto os segundos restantes (40.5) serão formatados separadamente.

    resto = segundos - (minutos * 60)
    # O resto é calculado subtraindo o número total de minutos (convertido de volta para segundos) 
    # do tempo total em segundos. Isso nos dá o número de segundos restantes que não formam um minuto completo, 
    # e que devem ser formatados como a parte de segundos na representação final do tempo. Por exemplo, 
    # se o tempo total for 100.5 segundos, e os minutos forem calculados como 1, o resto será 100.5 - (1 * 60) = 40.5 segundos, 
    # que é a parte que será exibida após os minutos na formatação do tempo (1:40.5).

    resto_arredondado = round(resto, 3)
    # O resto é arredondado para 3 casas decimais usando a função round(), para garantir que a 
    # representação dos segundos seja mais precisa e legível, especialmente quando os tempos incluem frações de segundo. 
    # Isso é importante para simulações de corrida, onde diferenças de tempo podem ser muito pequenas e 
    # significativas para o resultado final. Por exemplo, se o resto for 40.56789 segundos, ele será arredondado para 40.568 segundos 
    # na formatação final do tempo.

    texto_resto = str(resto_arredondado)

    if resto < 10:
        texto_resto = "0" + texto_resto
        # Se o número de segundos for menor que 10, é adicionado um zero à esquerda para garantir 
        # que a formatação do tempo seja consistente e legível. Isso é importante para manter o 
        # formato padrão de minutos e segundos, onde os segundos sempre aparecem com dois dígitos, 
        # mesmo quando são menores que 10. Por exemplo, se o resto for 5.678 segundos, ele será 
        # formatado como "05.678" em vez de "5.678", para que a representação do tempo seja mais 
        # clara e fácil de entender (1:05.678 em vez de 1:5.678).

    return str(minutos) + ":" + texto_resto 
    # A função retorna a string formatada do tempo, combinando os minutos e os segundos (com a formatação adequada)
    # em um formato de "minutos:segundos". Por exemplo, se o tempo total for 100.5 segundos, a função calculará
    # 1 minuto e 40.5 segundos, e retornará a string "1:40.5" como resultado final da formatação do tempo. 
    # Essa representação é mais intuitiva e fácil de ler para os usuários, especialmente em um contexto de corrida
    #  onde os tempos são frequentemente expressos nesse formato.


def simular_corrida(equipes, pistas):
    # Funcao que orquestra toda a corrida.
    print("")
    print("--- SIMULAR CORRIDA ---")


    # 1. Escolher pista
    listar_pistas(pistas)
    indice_pista = ler_numero_inteiro("Numero da pista para a corrida: ", 1, len(pistas)) - 1
    pista = pistas[indice_pista]

    # 2. Sortear clima
    clima = sortear_clima()
    print("")
    print(">>> Clima sorteado: " + clima + " <<<")

    # 3. Para cada equipe: escolher piloto e pneu
    pilotos_escalados = []
    pneus_escolhidos = []
    for equipe in equipes:
        # Para cada equipe na lista de equipes, a função escolher_piloto_da_equipe() é chamada para permitir 
        # que o usuário escolha qual piloto da equipe irá correr, e o piloto escolhido é armazenado na lista 
        # pilotos_escalados. Em seguida, a função escolher_pneu() é chamada para que o usuário escolha o pneu
        #  adequado para a equipe, piloto e clima atual, e o pneu escolhido é armazenado na lista pneus_escolhidos.
        #  Essas listas serão usadas posteriormente para calcular os tempos de cada equipe durante a simulação da corrida.

        piloto_escolhido = escolher_piloto_da_equipe(equipe)

        # O piloto escolhido para cada equipe é adicionado à lista pilotos_escalados, que mantém o registro 
        # de quais pilotos estão participando da corrida. Essa informação é importante para a simulação, 
        # pois os tempos de cada equipe serão associados ao piloto escolhido, e o resultado final da corrida 
        # exibirá o nome do piloto vencedor junto com a marca da equipe.
        pilotos_escalados.append(piloto_escolhido)

        # O pneu escolhido para cada equipe é adicionado à lista pneus_escolhidos, que mantém o 
        # registro dos pneus selecionados por cada equipe para a corrida. Essa informação é crucial 
        # para a simulação, pois os tempos de cada equipe serão influenciados pela escolha do pneu 
        # m relação ao clima sorteado, e a penalidade por escolher um pneu inadequado será calculada 
        # com base nessa escolha. Além disso, o resultado final da corrida exibirá o tipo de pneu usado 
        # por cada equipe, proporcionando uma visão completa das decisões estratégicas tomadas pelos
        # usuários durante a simulação.
        pneu = escolher_pneu(equipe[0], piloto_escolhido, clima)
        # A função escolher_pneu() é chamada para cada equipe, permitindo que o usuário escolha o pneu
        #  adequado para a equipe, piloto e clima atual. O pneu escolhido é adicionado à lista pneus_escolhidos, 
        # que será usada posteriormente para calcular os tempos de cada equipe durante a simulação da corrida. 
        # A escolha do pneu é uma parte importante da estratégia da corrida, pois diferentes pneus têm desempenho
        #  variado dependendo das condições climáticas, e isso afetará diretamente os tempos de cada equipe e o 
        # resultado final da corrida.

        pneus_escolhidos.append(pneu)
        # A função escolher_pneu() é chamada para cada equipe, permitindo que o usuário escolha o 
        # pneu adequado para a equipe, piloto e clima atual. O pneu escolhido é adicionado à lista
        #  pneus_escolhidos, que será usada posteriormente para calcular os tempos de cada equipe durante
        #  a simulação da corrida. A escolha do pneu é uma parte importante da estratégia da corrida, 
        # pois diferentes pneus têm desempenho variado dependendo das condições climáticas, e isso afetará 
        # diretamente os tempos de cada equipe e o resultado final da corrida.

    print("")
    print("========== INICIANDO A CORRIDA ==========")
    print("Pista: " + pista[0] + " | Clima: " + clima)
    print("=========================================")

    # 4. Lista de tempos totais (zerada)
    tempos_totais = []
    for i in range(len(equipes)):
        tempos_totais.append(0)

    # 5. Simular voltas
    numero_de_voltas = 3
    for volta in range(1, numero_de_voltas + 1):
        print("")
        print("--- Volta " + str(volta) + " ---")
        for i in range(len(equipes)):
            tempo = calcular_tempo_volta(pista, pneus_escolhidos[i], clima)
            tempos_totais[i] = tempos_totais[i] + tempo
            print(equipes[i][0] + " - " + pilotos_escalados[i] +
                  " (" + pneus_escolhidos[i] + "): " + formatar_tempo(tempo))


    # 6. Resultado final ordenado
    print("")
    print("========== RESULTADO FINAL ==========")
    resultado = []
    for i in range(len(equipes)):
        resultado.append([tempos_totais[i], equipes[i][0], pilotos_escalados[i]])
    resultado.sort()

    for posicao in range(len(resultado)):
        marca = resultado[posicao][1]
        piloto = resultado[posicao][2]
        tempo_total = resultado[posicao][0]
        print(str(posicao + 1) + "o lugar: " + marca + " (" + piloto + ") - Tempo total: " + formatar_tempo(tempo_total))
    print("=====================================")
    print("VENCEDOR: " + resultado[0][1] + " com " + resultado[0][2] + "!")
