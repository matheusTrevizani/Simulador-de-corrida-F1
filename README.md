# 🏎️ Simulador de Corridas F1 
> ⚠️ Projeto não oficial, sem vínculo com a Fórmula 1 ou suas equipes

Simulador de corridas de Fórmula 1 em **Python**, executado no terminal. Você gerencia equipes e pistas e, na hora da corrida, escolhe piloto e pneu de cada equipe. O clima é sorteado e a estratégia de pneus influencia diretamente o resultado.

## ✨ Funcionalidades

- **CRUD de equipes:** cadastrar, listar, atualizar e excluir (com confirmação)
- **CRUD de pistas:** cadastrar, listar, atualizar e excluir, com tempo mínimo e máximo de cada um dos 3 setores
- **Simulação de corrida de 3 voltas**, com tempos por setor e resultado final ordenado
- **Clima aleatório:** Seco, Nublado, Chuva Leve ou Chuva Intensa
- **Escolha de pneus:** Macio, Médio, Duro, Intermediário ou Chuva
- **Penalidade de tempo** quando o pneu não combina com o clima
- **Validação de entradas:** campos vazios e números fora do intervalo são recusados
- **Dados iniciais prontos** para testar sem cadastrar nada

## 🧠 Como a corrida funciona

1. Você escolhe a pista.
2. O clima é sorteado.
3. Para cada equipe, você escolhe qual piloto corre e qual pneu usar.
4. A cada volta, o tempo de cada piloto é calculado assim:

```
tempo da volta = setor 1 + setor 2 + setor 3 + penalidade do pneu + variação aleatória
```

- Cada setor recebe um valor aleatório entre o mínimo e o máximo definidos na pista.
- A penalidade é de 0 segundo se o pneu é adequado ao clima e aumenta conforme o erro (por exemplo, pneu Macio na Chuva Intensa soma 12 segundos).
- A variação aleatória fica entre -0,5 e +0,5 segundo.

5. No fim, aparecem a classificação e o vencedor.

## 📦 Dados iniciais

**Equipes** (duplas da F1 2025): McLaren, Ferrari e Red Bull.

**Pistas:** Spa-Francorchamps, Monza e Interlagos.

## 🚀 Como executar

**Requisito:** [Python 3](https://www.python.org/downloads/) instalado. Não precisa instalar nenhuma biblioteca extra.

```bash
# 1. Clone o repositório
git clone https://github.com/matheusTrevizani/Simulador-de-corrida-F1.git

# 2. Entre na pasta do simulador
cd Simulador-de-corrida-F1/SIMULADOR

# 3. Execute
python main.py
```

Em alguns sistemas (Linux e macOS) o comando pode ser `python3 main.py`.

## 🕹️ Menu do programa

```
========================================
       SIMULADOR DE CORRIDAS F1
========================================
[1] Cadastrar equipe
[2] Listar equipes
[3] Atualizar equipe
[4] Excluir equipe
----------------------------------------
[5] Cadastrar pista
[6] Listar pistas
[7] Atualizar pista
[8] Excluir pista
----------------------------------------
[9] Simular corrida
[0] Sair
========================================
```

## 🗂️ Estrutura do projeto

```
SIMULADOR/
├── main.py             # Ponto de entrada e laço principal do menu
├── menu.py             # Exibe o menu e lê a opção
├── equipes.py          # CRUD de equipes
├── pistas.py           # CRUD de pistas
├── corrida.py          # Lógica da simulação (clima, pneus, tempos)
├── dados_iniciais.py   # Equipes e pistas carregadas ao iniciar
└── validacoes.py       # Funções de validação de entrada
```

## 🛠️ Tecnologias

- Python 3
- Módulos da biblioteca padrão: `random` e `math`

## ⚠️ Observações

- Os dados ficam apenas na memória: ao fechar o programa, equipes e pistas cadastradas são perdidas e voltam os dados iniciais.
- Este é um projeto de estudo. Os tempos e penalidades são aproximações para fins de simulação.

## 👤 Autor

**Matheus Botti Trevizani**

[![GitHub](https://img.shields.io/badge/GitHub-matheusTrevizani-181717?logo=github)](https://github.com/matheusTrevizani)
