import pandas as pd
from io import StringIO


def extrair_estatisticas_campeao(html_content, year, competition_id=24):
    try:
        # 1. Extrair todas as tabelas do HTML
        all_tables = pd.read_html(StringIO(html_content))

        # 2. Localizar a Tabela Geral (Overall) para achar o campeão
        # Procuramos a tabela que tem 'Squad' ou 'Team' e o índice 0 é o campeão
        df_overall = None
        for table in all_tables:
            if any('Squad' in str(col) for col in table.columns):
                df_overall = table
                break

        if df_overall is None:
            return None

        # O campeão é o primeiro time da tabela geral
        # Tratando caso a coluna seja Multi-index ou simples
        campeao = df_overall.iloc[0, 1]
        print(f"   🏆 Campeão identificado: {campeao}")

        df_home_away = None
        for table in all_tables:
            content_str = str(table.columns)
            if 'Home' in content_str and 'Away' in content_str:
                df_home_away = table
                break

        if df_home_away is None:
            return None

        if isinstance(df_home_away.columns, pd.MultiIndex):
            df_home_away.columns = ['_'.join(col).strip() for col in df_home_away.columns.values]

        col_squad = [c for c in df_home_away.columns if 'Squad' in c][0]
        col_w_home = [c for c in df_home_away.columns if 'Home_W' in c or 'Home_Wins' in c][0]
        col_mp_home = [c for c in df_home_away.columns if 'Home_MP' in c or 'Home_Matches Played' in c][0]

        df_campeao = df_home_away[df_home_away[col_squad] == campeao].copy()

        if df_campeao.empty:
            df_campeao = df_home_away[df_home_away[col_squad].str.contains(campeao, na=False)].copy()

        stats_row = df_campeao.iloc[0]

        wins = pd.to_numeric(stats_row[col_w_home], errors='coerce')
        matches = pd.to_numeric(stats_row[col_mp_home], errors='coerce')

        return {
            'Year': year,
            'Squad': campeao,
            'Wins_Home': wins,
            'Matches_Home': matches,
            'Avg_Wins_Home': wins / matches if matches > 0 else 0
        }

    except Exception as e:
        print(f"   ⚠️ Erro ao processar dados de {year}: {e}")
        return None