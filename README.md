# Análise Exploratória (EDA) — Desempenho em Casa dos Campeões do Brasileirão

> *Exploratory Data Analysis (EDA) and automated data collection evaluating the historical home-win rate of Brazilian Série A champions (2014–2025).*

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Wrangling-150458?style=flat-square&logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn_&_Matplotlib-Visualization-4C72B0?style=flat-square)
![Selenium](https://img.shields.io/badge/Selenium-Data_Collection-43B02A?style=flat-square&logo=selenium&logoColor=white)

---

## Pergunta Analítica

Qual é o peso real do **mando de campo** nas campanhas campeãs do Campeonato Brasileiro Série A na era dos pontos corridos recente (`2014–2025`), e como esse aproveitamento oscila entre temporadas dominantes e edições mais equilibradas?

Este estudo automatiza a coleta das tabelas oficiais por temporada no [FBref](https://fbref.com/), isola o desempenho como mandante do clube campeão de cada edição com `Pandas` (tratando tabelas *MultiIndex*) e gera visualizações comparativas em `Matplotlib` e `Seaborn`.

---

## Principais Observações nos Dados (`2014–2025`)

A partir da série consolidada em `resultados_campeoes.csv` (`19` partidas em casa por edição completa entre `2014` e `2025`):
- **Picos de dominância como mandante:** **Flamengo (2019)** e **Atlético Mineiro (2021)** registraram **17 vitórias em 19 jogos em casa (`89,47%`)**.
- **Menor taxa entre campeões do recorte:** **Flamengo (2020)** conquistou o título com **11 vitórias em 19 jogos como mandante (`57,89%`)**, temporada atípica disputada sem público nos estádios durante a pandemia.
- **Patamar recorrente de título:** em `9` das `12` temporadas completas analisadas (`2014–2025`), o campeão venceu ao menos **`14` dos `19` jogos em casa (`>= 73,68%`)**.

---

## Estrutura do Repositório

```text
Media-Vitorias-Casa-Brasileirao/
├── main.py                   # Orquestração incremental da coleta anual + geração dos gráficos
├── driver_factory.py         # Configuração headless do WebDriver (Selenium)
├── parser.py                 # Parsing HTML e achatamento de tabelas MultiIndex com Pandas
├── visualizer.py             # Série temporal com linha de média histórica e gráfico comparativo
├── resultados_campeoes.csv   # Dataset estruturado resultante da coleta
└── requirements.txt
```

---

## Como Executar Localmente

```bash
git clone https://github.com/WnMoura/Media-Vitorias-Casa-Brasileirao.git
cd Media-Vitorias-Casa-Brasileirao

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
python main.py
```

Caso `resultados_campeoes.csv` já contenha os anos anteriores, o script pula automaticamente temporadas já processadas e gera os arquivos visuais `evolucao_campeoes.png` e `barras_vitorias.png`.
