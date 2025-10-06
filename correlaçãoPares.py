import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr, spearmanr
import itertools

# --- Configuração ---
CORRELATION_METHOD = 'pearson' # Altere para 'spearman' se desejar o método não-paramétrico
SIGNIFICANCE_LEVEL = 0.05      # Nível de significância (alfa)

# --- 1. Carregamento e Preparação dos Dados ---
try:
    # ATENÇÃO: Substitua 'housing.csv' pelo caminho correto do seu arquivo.
    df = pd.read_csv('HousingData.csv')
except FileNotFoundError:
    print("Erro: O arquivo 'housing.csv' não foi encontrado. Verifique o caminho.")
    exit()

# Selecionar apenas colunas numéricas
df_numerico = df.select_dtypes(include=['number'])
colunas = df_numerico.columns

# --- 2. Geração da Análise Detalhada (DataFrame) ---

resultados = []

# Combinações de pares de colunas (para evitar duplicatas e correlação de si mesma)
for var1, var2 in itertools.combinations(colunas, 2):
    
    # 2.1. Cálculo do Valor (r) e Confirmação (p-valor)
    if CORRELATION_METHOD == 'spearman':
        valor_r, p_valor = spearmanr(df_numerico[var1].dropna(), df_numerico[var2].dropna())
    else: # Pearson
        # O teste de Pearson precisa de dados completos para o par, usamos dropna() para pares
        temp_df = df_numerico[[var1, var2]].dropna()
        valor_r, p_valor = pearsonr(temp_df[var1], temp_df[var2])

    # 2.2. Determinação da Direção
    direcao = 'Positiva' if valor_r >= 0 else 'Negativa'

    # 2.3. Determinação da Força (Regra de Bolso)
    abs_r = abs(valor_r)
    if abs_r >= 0.7:
        forca = 'Forte'
    elif abs_r >= 0.5:
        forca = 'Moderada'
    elif abs_r >= 0.3:
        forca = 'Fraca'
    else:
        forca = 'Muito Fraca/Nula'
        
    # 2.4. Determinação da Confirmação (Teste de Hipótese)
    confirmacao = f'Confirmada (p < {SIGNIFICANCE_LEVEL})' if p_valor < SIGNIFICANCE_LEVEL else 'Não Confirmada (p >= 0.05)'

    # Adicionar o resultado à lista
    resultados.append({
        'var1': var1,
        'var2': var2,
        'valor': round(valor_r, 4),
        'direção': direcao,
        'força': forca,
        'confirmação': confirmacao,
        'p_valor': f"{p_valor:.3e}" # Formato científico para p-valor
    })

# Criação do DataFrame final de análise
analise_correlacao_df = pd.DataFrame(resultados)

# Exibir apenas as colunas relevantes para o relatório
print("\n--- ANÁLISE DETALHADA DE CORRELAÇÃO ---")
print(f"Método utilizado: {CORRELATION_METHOD.capitalize()}")
print(analise_correlacao_df[['var1', 'var2', 'valor', 'direção', 'força', 'confirmação']])

# --- 3. Geração do Heatmap (Visualização Completa) ---

# Recalcular a matriz apenas para o Heatmap
matriz_correlacao_visual = df_numerico.corr(method=CORRELATION_METHOD)

plt.figure(figsize=(10, 8))

# Criação do Heatmap
sns.heatmap(
    matriz_correlacao_visual,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=.5,
    cbar_kws={'label': f'Coeficiente de Correlação ({CORRELATION_METHOD.capitalize()})'}
)

plt.title(f'Matriz de Correlação ({CORRELATION_METHOD.capitalize()})', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()