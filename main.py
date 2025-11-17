from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from io import StringIO


BASE_URL = 'https://fbref.com/en/comps/24/{year}/{year}-Serie-A-Stats'
COMPETITION_ID = 24
ANOS_PARA_ANALISAR = [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025]

service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
options.add_argument('--headless')
options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36')

def extrair_dados_campeao_por_ano(year):

    url = BASE_URL.format(year=year)

    ID_TABELA_GERAL = f'results{year}{COMPETITION_ID}1_overall'
    ID_TABELA_HOME = f'results{year}{COMPETITION_ID}1_home_away'

    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get(url)
        time.sleep(5)

        html = driver.page_source

        df_overall_list = pd.read_html(StringIO(html), attrs={'id': ID_TABELA_GERAL})
        if not df_overall_list:
            print(f"Tabela Geral nao encontrada para {year}. Pulando.")
            return None

        df_overall = df_overall_list[0]
        nome_coluna_campeao_geral = df_overall.columns[1]
        df_overall = df_overall.rename(columns={nome_coluna_campeao_geral: 'Squad'})
        campeao = df_overall['Squad'].iloc[0]
        print(f"Ano {year}: Campeao encontrado: {campeao}")

        all_tables = pd.read_html(StringIO(html))

        if len(all_tables) < 2:
            print(f" Apenas a tabela Geral foi encontrada para {year}. Pulando.")

        df_stats = all_tables[1]

        df_stats.columns = ['_'.join(col).strip() for col in df_stats.columns.values]
        nome_coluna_squad_stats = df_stats.columns[1]
        df_stats = df_stats.rename(columns={nome_coluna_squad_stats: 'Squad'})

        try:
            col_W_Home = df_stats.filter(regex='_W$').columns[0]
            col_MP_Home = df_stats.filter(regex='_MP$').columns[0]
        except IndexError:
            print(f" Aviso: Colunas W/MP de {year} não encontradas por regex. Usando índice posicional.")

        df_stats = df_stats.rename(columns={col_W_Home: 'Wins_Home', col_MP_Home: 'Matches_Home'})
        df_campeao = df_stats[df_stats['Squad'] == campeao].copy()

        if df_campeao.empty:
            print(f"Time '{campeao}' nao encontrado na tabela de Casa de {year}. Pulando.")
            return None

        stats = df_campeao [['Squad', 'Wins_Home', 'Matches_Home']].iloc[0]
        stats ['Year'] = year
        stats ['Wins_Home'] = pd.to_numeric(stats ['Wins_Home'], errors='coerce')
        stats ['Matches_Home'] = pd.to_numeric(stats ['Matches_Home'], errors='coerce')

        stats ['Avg_Wins_Home'] = stats ['Wins_Home'] / stats ['Matches_Home']

        return stats.to_dict()

    except Exception as e:
        print(f"❌ Erro na extração do ano {year}: {e}")
        return None
    finally:
        driver.quit()

def realizar_camparacao_escalavel(anos):

      all_data = []

      print(f" --- Iniciando Extracao para os anos: {anos} ---")

      for year in anos:
          data = extrair_dados_campeao_por_ano(year)
          if data:
              all_data.append(data)

      if not all_data:
          print("\n Nao foi possivel extrair dados para comparacao. ")
          return

      df_results = pd.DataFrame(all_data).set_index('Year').sort_index()
      print("\n" + "=" * 50)
      print("## 🏆 Resultados Consolidados dos Campeões")
      print("=" * 50)

      print(df_results[['Squad', 'Wins_Home', 'Matches_Home']].to_markdown(floatfmt=".4f"))
      print("\n" + "=" * 50)
      print("## 📈 Análise de Escalabilidade: Média de Vitórias em Casa")
      print("=" * 50)

      if len(df_results) >= 2:
          last_year = df_results.index[-1]
          last_avg = df_results.loc[last_year]['Avg_Wins_Home']
          last_squad = df_results.loc[last_year]['Squad']

          print(f"Média de Vitórias em Casa do Campeão de **{last_year} ({last_squad})**: **{last_avg:.4f}**")
          print("\nComparação com os anos anteriores:")

          for index in df_results.index[:-1]:
              prev_year = index
              prev_avg = df_results.loc[prev_year]['Avg_Wins_Home']
              prev_squad = df_results.loc[prev_year]['Squad']

              diferenca = last_avg - prev_avg
              percent_diferenca = (diferenca / prev_avg) * 100 if prev_avg != 0 else 0

              if diferenca > 0:
                  resultado = f"melhor em casa"
                  sinal = "+"
              elif diferenca < 0:
                  resultado = f"pior em casa"
                  sinal = ""
              else:
                  resultado = f"igual em casa"
                  sinal = ""

              print(
                  f"* Vs {prev_year} ({prev_squad}): Média de {prev_avg:.4f}. ({sinal}{percent_diferenca:.2f}%) {resultado}")

      else:
        print("Dados insuficientes (menos de 2 anos) para realizar a comparação.")

      print("\n" + "=" * 50)
      print("## Media Historica para ser Campeao")
      print("=" * 50)

      media_geral_vitorias = df_results['Avg_Wins_Home'].mean()

      vitorias_necessarias = media_geral_vitorias * 19

      print(f"Baseado nos campeões de {df_results.index[0]} a {df_results.index[-1]}:")
      print(
          f"* Um time para ser campeão precisa ter, em média, uma taxa de vitórias em casa de **{media_geral_vitorias:.4f}** (ou **{media_geral_vitorias * 100:.2f}%**).")
      print(
          f"* Isso equivale a uma média de aproximadamente **{vitorias_necessarias:.1f} vitórias** em {df_results['Matches_Home'].iloc[0]} jogos em casa.")




realizar_camparacao_escalavel(ANOS_PARA_ANALISAR)