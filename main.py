import time
import random
import pandas as pd
import os
from driver_factory import get_driver
from parser import extrair_estatisticas_campeao
from visualizer import gerar_graficos

ANOS = list(range(2014, 2026))
URL_TEMPLATE = 'https://fbref.com/en/comps/24/{year}/{year}-Serie-A-Stats'
ARQUIVO_SAIDA = 'resultados_campeoes.csv'


def main():
    resultados = []

    if os.path.exists(ARQUIVO_SAIDA):
        df_existente = pd.read_csv(ARQUIVO_SAIDA)
        resultados = df_existente.to_dict('records')
        anos_ja_feitos = set(df_existente['Year'].tolist())
    else:
        anos_ja_feitos = set()

    for ano in ANOS:
        if ano in anos_ja_feitos:
            print(f"⏩ Pulando {ano}, já coletado.")
            continue

        print(f"🔍 Coletando dados de {ano}...")
        driver = get_driver()

        try:
            driver.get(URL_TEMPLATE.format(year=ano))
            time.sleep(random.uniform(6, 10))  # Delay humano

            html = driver.page_source
            dados = extrair_estatisticas_campeao(html, ano)

            if dados:
                resultados.append(dados)
                pd.DataFrame(resultados).to_csv(ARQUIVO_SAIDA, index=False)
                print(f"✅ {dados['Squad']} adicionado.")

        except Exception as e:
            print(f"❌ Falha crítica em {ano}: {e}")
        finally:
            driver.quit()  # Fecha a sessão do navegador

        # Pausa extra entre anos para evitar banimento de IP
        time.sleep(random.uniform(3, 5))

    print("\n🚀 Coleta concluida!")

    if os.path.exists(ARQUIVO_SAIDA):
        print("📊 Gerando visualizações automáticas...")
        gerar_graficos(ARQUIVO_SAIDA)
    else:
        print("Arquivo de dados nao existe! Portanto os Graficos nao foram gerados.")

if __name__ == "__main__":
    main()