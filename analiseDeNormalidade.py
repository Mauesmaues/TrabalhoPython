import pandas as pd
from scipy.stats import shapiro

#carregando dataFrame
df = pd.read_csv('HousingData.csv')

#Shapiro para analise de normalidade pq o csv tem menos de 5000 linhas
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    stat, p = shapiro(df[coluna].dropna())
    print(f'Coluna: {coluna} | Estatística: {stat:.4f} | p-valor: {p:.4f}')
    if p > 0.05:
        print(f'A distribuição da coluna {coluna} é normal (falha ao rejeitar H0)')
    else:
        print(f'A distribuição da coluna {coluna} não é normal (rejeita H0)')
    print('---')

import seaborn as sns
import matplotlib.pyplot as plt

df_numerico = df.select_dtypes(include=['number'])

# # 2. Configurar o gráfico
# plt.figure(figsize=(18, 6))

# # 3. Gerar o Box Plot para todas as colunas numéricas
# sns.boxplot(data=df_numerico)

# plt.title('Análise de Quartis e Outliers (Box Plots)')
# plt.ylabel('Valores')
# plt.xticks(rotation=45, ha='right') # Para garantir que os nomes das colunas não se sobreponham
# plt.grid(axis='y', alpha=0.5)
# plt.tight_layout()
# plt.show()


# 1. Resumo estatístico (concentração)
print("="*60)
print("ANÁLISE DE CONCENTRAÇÃO E DISTRIBUIÇÃO")
print("="*60)
print(df.describe())

# Análise detalhada de quartis
print("\n" + "="*40)
print("ANÁLISE DE QUARTIS POR VARIÁVEL")
print("="*40)
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    dados = df[coluna].dropna()
    q1 = dados.quantile(0.25)
    q2 = dados.median()
    q3 = dados.quantile(0.75)
    iqr = q3 - q1
    
    print(f"\n{coluna}:")
    print(f"  Q1 (25%): {q1:.3f}")
    print(f"  Q2 (Mediana): {q2:.3f}")
    print(f"  Q3 (75%): {q3:.3f}")
    print(f"  IQR: {iqr:.3f}")
    print(f"  Amplitude: {dados.max() - dados.min():.3f}")

# Análise de colunas categóricas
print("\n" + "="*40)
print("ANÁLISE DE COLUNAS CATEGÓRICAS")
print("="*40)

# CHAS é a única variável categórica clara (0/1 - proximidade ao rio)
if 'CHAS' in df.columns:
    print(f"\nCHAS (Proximidade ao Rio Charles):")
    contagem = df['CHAS'].value_counts()
    moda = df['CHAS'].mode()[0]
    print(f"  Moda: {moda}")
    print(f"  Distribuição:")
    for valor, freq in contagem.items():
        porcentagem = (freq/len(df))*100
        print(f"    {valor}: {freq} ({porcentagem:.1f}%)")

# Verificar outras possíveis categóricas (variáveis com poucos valores únicos)
print(f"\nVerificando variáveis numéricas que podem ser categóricas:")
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    valores_unicos = df[coluna].nunique()
    if valores_unicos <= 10:  # Possível categórica
        print(f"  {coluna}: {valores_unicos} valores únicos")
        if coluna == 'RAD':  # Índice de acessibilidade
            print(f"    Valores: {sorted(df[coluna].unique())}")
            moda_rad = df[coluna].mode()[0]
            print(f"    Moda: {moda_rad}")

# 2. Visualizar distribuição de cada coluna numérica
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    plt.figure(figsize=(6,4))
    sns.histplot(df[coluna].dropna(), kde=True)
    plt.title(f"Distribuição da coluna: {coluna}")
    plt.show()
    
    sns.boxplot(x=df[coluna])
    plt.title(f"Boxplot da coluna: {coluna}")
    plt.show()
