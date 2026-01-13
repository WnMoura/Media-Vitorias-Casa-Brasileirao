import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def gerar_graficos(caminho_csv='resultados_campeoes.csv'):
    try:
        df = pd.read_csv(caminho_csv)
        df = df.sort_values('Year')

        sns.set_theme(style="whitegrid")
        plt.rcParams["figure.figsize"] = (12, 6)

        plt.figure()
        ax1 = sns.lineplot(data=df, x='Year', y='Avg_Wins_Home', marker='o', color='forestgreen', linewidth=2.5)

        media_h = df['Avg_Wins_Home'].mean()
        plt.axhline(y=media_h, color='red', linestyle='--', label=f'Média Histórica ({media_h:.2%})')

        plt.title('Evolução da Taxa de Vitórias em Casa dos Campeões (Série A)', fontsize=24, pad=20)
        plt.ylabel('Aproveitamento (0.0 a 1.0)')
        plt.xlabel('Ano')
        plt.ylim(0, 1.1)
        plt.legend()

        for i in range(df.shape[0]):
            plt.text(df.Year.iloc[i], df.Avg_Wins_Home.iloc[i] + 0.02,
                     df.Squad.iloc[i], fontsize=9, ha='center', rotation=45)

        plt.tight_layout()
        plt.savefig(f'evolucao_campeoes.png')
        print("✅ Gráfico de evolução salvo como 'evolucao_campeoes.png'")

        plt.figure()
        df_melted = df.melt(id_vars=['Year', 'Squad'], value_vars=['Wins_Home', 'Matches_Home'],
                            var_name='Metrica', value_name='Quantidade')

        sns.barplot(data=df_melted, x='Year', y='Quantidade', hue='Metrica', palette='viridis')

        plt.title('Vitórias em Casa vs Total de Jogos em Casa', fontsize=14)
        plt.ylabel('Quantidade de Partidas')
        plt.legend(title='')

        plt.tight_layout()
        plt.savefig('barras_vitorias.png')
        print("✅ Gráfico de barras salvo como 'barras_vitorias.png'")

        plt.show()

    except Exception as e:
        print(f"❌ Erro ao gerar gráficos: {e}")
