# =============================================================
# MODULO: dados_iniciais.py
# =============================================================
# Carrega equipes e pistas ja cadastradas quando o programa abre,
# para a apresentacao nao comecar do zero.
# =============================================================


def carregar_dados_iniciais(equipes, pistas):
    # Duplas reais da F1 2025
    equipes.append(["McLaren", "Piastri", "Norris"])
    equipes.append(["Ferrari", "Leclerc", "Hamilton"])
    equipes.append(["Red Bull", "Verstappen", "Tsunoda"])
    
    # Tempos baseados em dados reais
    pistas.append(["Spa-Francorchamps", 26, 27, 42, 43, 30, 31])
    pistas.append(["Monza", 25, 26, 27, 28, 27, 28])
    pistas.append(["Interlagos", 17, 18, 37, 38, 16, 17])
