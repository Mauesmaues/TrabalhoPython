import pandas as pd
import numpy as np
from scipy.stats import ttest_ind

# Carregar dados
df = pd.read_csv('HousingData.csv')

print('=== VERIFICAÇÃO DOS DADOS APRESENTADOS NOS SLIDES ===\n')

# 1. Verificar quartis de MEDV
print('1. QUARTIS DE PREÇOS (MEDV):')
q1, q2, q3 = df['MEDV'].quantile([0.25, 0.5, 0.75])
print(f'Q1: ${q1:.1f}k | Q2: ${q2:.1f}k | Q3: ${q3:.1f}k')
print()

# 2. Verificar distribuição CHAS
print('2. DISTRIBUIÇÃO CHAS (Rio Charles):')
chas_counts = df['CHAS'].value_counts()
total = len(df)
for valor in [0, 1]:
    count = chas_counts[valor]
    pct = (count/total)*100
    print(f'CHAS {valor}: {count} bairros ({pct:.1f}%)')
print()

# 3. Verificar top 6 correlações com MEDV
print('3. TOP 6 CORRELAÇÕES COM MEDV:')
correlacoes_medv = df.corr()['MEDV'].drop('MEDV')
top_6 = correlacoes_medv.abs().sort_values(ascending=False).head(6)
for i, (var, _) in enumerate(top_6.items(), 1):
    corr_valor = correlacoes_medv[var]
    print(f'{i}º {var}: {corr_valor:.3f}')
print()

# 4. Verificar teste Rio Charles
print('4. TESTE RIO CHARLES:')
grupo_longe = df[df['CHAS'] == 0]['MEDV']
grupo_rio = df[df['CHAS'] == 1]['MEDV']
print(f'Longe do Rio - Média: ${grupo_longe.mean():.1f}k, n={len(grupo_longe)}')
print(f'Próximo ao Rio - Média: ${grupo_rio.mean():.1f}k, n={len(grupo_rio)}')
diferenca = grupo_rio.mean() - grupo_longe.mean()
percentual = (diferenca / grupo_longe.mean()) * 100
print(f'Diferença: +${diferenca:.1f}k (+{percentual:.1f}%)')

# Teste t
t_stat, p_valor = ttest_ind(grupo_rio, grupo_longe)
print(f'Teste t: p-valor = {p_valor:.6f}')
print()

# 5. Verificar quartis de criminalidade
print('5. ANÁLISE CRIMINALIDADE POR QUARTIS:')
df_temp = df.copy()
df_temp['CRIM_quartil'] = pd.qcut(df_temp['CRIM'], q=4, labels=['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta'])

for nivel in ['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta']:
    media = df_temp[df_temp['CRIM_quartil'] == nivel]['MEDV'].mean()
    print(f'{nivel} Criminalidade: ${media:.1f}k')

baixa_media = df_temp[df_temp['CRIM_quartil'] == 'Baixa']['MEDV'].mean()
alta_media = df_temp[df_temp['CRIM_quartil'] == 'Alta']['MEDV'].mean()
diferenca_crime = baixa_media - alta_media
percentual_crime = (diferenca_crime / alta_media) * 100
print(f'Diferença Extremos: ${diferenca_crime:.1f}k ({percentual_crime:.0f}% mais caro)')
print()

# 6. Verificar ranges de variáveis principais
print('6. RANGES DAS VARIÁVEIS:')
print(f'MEDV: ${df["MEDV"].min():.0f}k a ${df["MEDV"].max():.0f}k')
print(f'CRIM: {df["CRIM"].min():.1f}% a {df["CRIM"].max():.0f}%')
print(f'RM: {df["RM"].min():.0f} a {df["RM"].max():.0f} quartos')
print(f'Média RM: {df["RM"].mean():.1f} quartos')
print()

# 7. Verificar status socioeconômico (LSTAT) correlação
print('7. VERIFICAÇÕES ADICIONAIS:')
lstat_corr = correlacoes_medv['LSTAT']
print(f'LSTAT correlação: {lstat_corr:.3f}')
r_squared = lstat_corr**2
print(f'R² (variação explicada): {r_squared:.3f} ({r_squared*100:.1f}%)')