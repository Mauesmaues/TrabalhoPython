import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind, mannwhitneyu
from scipy.stats import pearsonr

# Carregar dados
df = pd.read_csv('HousingData.csv')

print("="*80)
print("ANÁLISE DE HIPÓTESES COMPARATIVAS - VALORES DOS IMÓVEIS")
print("="*80)

# MEDV é a variável target (preços dos imóveis)
target = 'MEDV'

print(f"Variável analisada: {target} (Valor mediano das casas em $1000s)")
print(f"Estatísticas básicas do {target}:")
print(f"  Média: ${df[target].mean():.2f}k")
print(f"  Mediana: ${df[target].median():.2f}k")
print(f"  Desvio padrão: ${df[target].std():.2f}k")
print(f"  Min: ${df[target].min():.2f}k")
print(f"  Max: ${df[target].max():.2f}k")

# =============================================================================
# HIPÓTESE 1: Proximidade ao Rio Charles afeta os preços
# =============================================================================
print("\n" + "="*60)
print("HIPÓTESE 1: PROXIMIDADE AO RIO CHARLES vs PREÇOS")
print("="*60)

grupo_rio = df[df['CHAS'] == 1][target].dropna()
grupo_longe = df[df['CHAS'] == 0][target].dropna()

print(f"H0: Não há diferença nos preços entre imóveis próximos e distantes do rio")
print(f"H1: Há diferença significativa nos preços")

print(f"\nEstatísticas por grupo:")
print(f"  Próximo ao rio (CHAS=1): n={len(grupo_rio)}")
print(f"    Média: ${grupo_rio.mean():.2f}k")
print(f"    Mediana: ${grupo_rio.median():.2f}k")
print(f"    Desvio: ${grupo_rio.std():.2f}k")

print(f"  Distante do rio (CHAS=0): n={len(grupo_longe)}")
print(f"    Média: ${grupo_longe.mean():.2f}k")
print(f"    Mediana: ${grupo_longe.median():.2f}k")
print(f"    Desvio: ${grupo_longe.std():.2f}k")

diferenca = grupo_rio.mean() - grupo_longe.mean()
percentual = (diferenca / grupo_longe.mean()) * 100

print(f"\nDiferença absoluta: ${diferenca:.2f}k")
print(f"Diferença percentual: {percentual:.1f}%")

# Teste t para amostras independentes
t_stat, p_val = ttest_ind(grupo_rio, grupo_longe)
print(f"\nTeste t (amostras independentes):")
print(f"  Estatística t: {t_stat:.4f}")
print(f"  P-valor: {p_val:.6f}")
print(f"  Resultado: {'Rejeita H0' if p_val < 0.05 else 'Falha em rejeitar H0'} (α = 0.05)")

if p_val < 0.05:
    print(f"  Conclusão: Há evidência de diferença significativa nos preços")
else:
    print(f"  Conclusão: Não há evidência de diferença significativa nos preços")

# =============================================================================
# HIPÓTESE 2: Criminalidade afeta os preços (quartis)
# =============================================================================
print("\n" + "="*60)
print("HIPÓTESE 2: CRIMINALIDADE vs PREÇOS")
print("="*60)

print(f"H0: Não há diferença nos preços entre áreas com diferentes níveis de criminalidade")
print(f"H1: Há diferença significativa nos preços por nível de criminalidade")

# Criar quartis de criminalidade
df['CRIM_quartil'] = pd.qcut(df['CRIM'], q=4, labels=['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta'])

print(f"\nAnálise por quartis de criminalidade (CRIM):")
analise_crime = df.groupby('CRIM_quartil', observed=True)[target].agg(['count', 'mean', 'median', 'std']).round(2)
print(analise_crime)

# Comparar quartil mais baixo vs mais alto
crime_baixo = df[df['CRIM_quartil'] == 'Baixa'][target].dropna()
crime_alto = df[df['CRIM_quartil'] == 'Alta'][target].dropna()

diferenca_crime = crime_baixo.mean() - crime_alto.mean()
percentual_crime = (diferenca_crime / crime_alto.mean()) * 100

print(f"\nComparação: Crime Baixo vs Crime Alto")
print(f"  Diferença absoluta: ${diferenca_crime:.2f}k")
print(f"  Diferença percentual: {percentual_crime:.1f}%")

t_stat_crime, p_val_crime = ttest_ind(crime_baixo, crime_alto)
print(f"\nTeste t (Crime Baixo vs Alto):")
print(f"  Estatística t: {t_stat_crime:.4f}")
print(f"  P-valor: {p_val_crime:.6f}")
print(f"  Resultado: {'Rejeita H0' if p_val_crime < 0.05 else 'Falha em rejeitar H0'} (α = 0.05)")

# =============================================================================
# HIPÓTESE 3: Número de quartos afeta os preços
# =============================================================================
print("\n" + "="*60)
print("HIPÓTESE 3: NÚMERO DE QUARTOS vs PREÇOS")
print("="*60)

print(f"H0: Não há correlação entre número de quartos e preços")
print(f"H1: Há correlação significativa entre número de quartos e preços")

# Correlação RM vs MEDV
corr_quartos, p_corr_quartos = pearsonr(df['RM'].dropna(), df[target].dropna())
print(f"\nCorrelação RM (quartos) vs {target}:")
print(f"  Coeficiente de Pearson: {corr_quartos:.4f}")
print(f"  P-valor: {p_corr_quartos:.6f}")

if abs(corr_quartos) >= 0.7:
    forca = "forte"
elif abs(corr_quartos) >= 0.5:
    forca = "moderada"
elif abs(corr_quartos) >= 0.3:
    forca = "fraca"
else:
    forca = "muito fraca"

direcao = "positiva" if corr_quartos > 0 else "negativa"
print(f"  Força: {forca}")
print(f"  Direção: {direcao}")
print(f"  Resultado: {'Correlação significativa' if p_corr_quartos < 0.05 else 'Correlação não significativa'}")

# Criar categorias de quartos
df['RM_categoria'] = pd.cut(df['RM'], bins=3, labels=['Poucos quartos', 'Quartos moderados', 'Muitos quartos'])
analise_quartos = df.groupby('RM_categoria', observed=True)[target].agg(['count', 'mean', 'median', 'std']).round(2)
print(f"\nAnálise por categoria de quartos:")
print(analise_quartos)

# =============================================================================
# HIPÓTESE 4: Qualidade do ar afeta os preços
# =============================================================================
print("\n" + "="*60)
print("HIPÓTESE 4: QUALIDADE DO AR (NOX) vs PREÇOS")
print("="*60)

print(f"H0: Não há correlação entre poluição do ar e preços")
print(f"H1: Há correlação significativa entre poluição do ar e preços")

# Correlação NOX vs MEDV
corr_nox, p_corr_nox = pearsonr(df['NOX'].dropna(), df[target].dropna())
print(f"\nCorrelação NOX (poluição) vs {target}:")
print(f"  Coeficiente de Pearson: {corr_nox:.4f}")
print(f"  P-valor: {p_corr_nox:.6f}")

if abs(corr_nox) >= 0.7:
    forca_nox = "forte"
elif abs(corr_nox) >= 0.5:
    forca_nox = "moderada"
elif abs(corr_nox) >= 0.3:
    forca_nox = "fraca"
else:
    forca_nox = "muito fraca"

direcao_nox = "positiva" if corr_nox > 0 else "negativa"
print(f"  Força: {forca_nox}")
print(f"  Direção: {direcao_nox}")
print(f"  Resultado: {'Correlação significativa' if p_corr_nox < 0.05 else 'Correlação não significativa'}")

# =============================================================================
# VISUALIZAÇÕES DAS HIPÓTESES
# =============================================================================
print("\n" + "="*60)
print("GERANDO VISUALIZAÇÕES DAS HIPÓTESES")
print("="*60)

plt.figure(figsize=(20, 15))

# Gráfico 1: Rio Charles
plt.subplot(2, 3, 1)
df.boxplot(column=target, by='CHAS', ax=plt.gca())
plt.title(f'Hipótese 1: Proximidade ao Rio vs Preços\n(p = {p_val:.4f})')
plt.suptitle('')  # Remove título automático
plt.xlabel('Próximo ao Rio (0=Não, 1=Sim)')
plt.ylabel(f'Preço ({target})')

# Gráfico 2: Criminalidade
plt.subplot(2, 3, 2)
df.boxplot(column=target, by='CRIM_quartil', ax=plt.gca())
plt.title(f'Hipótese 2: Criminalidade vs Preços\n(p = {p_val_crime:.4f})')
plt.suptitle('')
plt.xlabel('Nível de Crime')
plt.ylabel(f'Preço ({target})')
plt.xticks(rotation=45)

# Gráfico 3: Quartos
plt.subplot(2, 3, 3)
plt.scatter(df['RM'], df[target], alpha=0.6, color='green')
plt.xlabel('Número de Quartos (RM)')
plt.ylabel(f'Preço ({target})')
plt.title(f'Hipótese 3: Quartos vs Preços\n(r = {corr_quartos:.3f}, p = {p_corr_quartos:.4f})')
plt.grid(True, alpha=0.3)

# Linha de tendência
z = np.polyfit(df['RM'].dropna(), df[target].dropna(), 1)
p_trend = np.poly1d(z)
plt.plot(df['RM'], p_trend(df['RM']), "r--", alpha=0.8)

# Gráfico 4: Qualidade do ar
plt.subplot(2, 3, 4)
plt.scatter(df['NOX'], df[target], alpha=0.6, color='brown')
plt.xlabel('Concentração NOX (Poluição)')
plt.ylabel(f'Preço ({target})')
plt.title(f'Hipótese 4: Poluição vs Preços\n(r = {corr_nox:.3f}, p = {p_corr_nox:.4f})')
plt.grid(True, alpha=0.3)

# Linha de tendência
z_nox = np.polyfit(df['NOX'].dropna(), df[target].dropna(), 1)
p_trend_nox = np.poly1d(z_nox)
plt.plot(df['NOX'], p_trend_nox(df['NOX']), "r--", alpha=0.8)

# Gráfico 5: Distribuição de preços
plt.subplot(2, 3, 5)
plt.hist(df[target].dropna(), bins=25, edgecolor='black', alpha=0.7, color='skyblue')
plt.xlabel(f'Preço ({target})')
plt.ylabel('Frequência')
plt.title('Distribuição dos Preços dos Imóveis')
plt.grid(True, alpha=0.3)

# Adicionar estatísticas
plt.axvline(df[target].mean(), color='red', linestyle='--', label=f'Média: ${df[target].mean():.1f}k')
plt.axvline(df[target].median(), color='blue', linestyle='--', label=f'Mediana: ${df[target].median():.1f}k')
plt.legend()

# Gráfico 6: Correlações top
plt.subplot(2, 3, 6)
# Selecionar apenas colunas numéricas para correlação
df_numerico = df.select_dtypes(include=[np.number])
correlacoes_top = df_numerico.corr()[target].abs().sort_values(ascending=False)[1:6]  # Top 5
correlacoes_top.plot(kind='bar', color='orange')
plt.title('Top 5 Correlações com Preços')
plt.ylabel('Correlação Absoluta')
plt.xlabel('Variáveis')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('hipoteses_comparativas_completas.png', dpi=300, bbox_inches='tight')
plt.show()

# =============================================================================
# RESUMO FINAL DAS HIPÓTESES
# =============================================================================
print("\n" + "="*80)
print("RESUMO FINAL DAS HIPÓTESES TESTADAS")
print("="*80)

print(f"1. PROXIMIDADE AO RIO CHARLES:")
print(f"   Diferença: ${diferenca:.2f}k ({percentual:.1f}%)")
print(f"   P-valor: {p_val:.6f}")
print(f"   Resultado: {'✅ SIGNIFICATIVA' if p_val < 0.05 else '❌ NÃO SIGNIFICATIVA'}")

print(f"\n2. CRIMINALIDADE:")
print(f"   Diferença (Baixa vs Alta): ${diferenca_crime:.2f}k ({percentual_crime:.1f}%)")
print(f"   P-valor: {p_val_crime:.6f}")
print(f"   Resultado: {'✅ SIGNIFICATIVA' if p_val_crime < 0.05 else '❌ NÃO SIGNIFICATIVA'}")

print(f"\n3. NÚMERO DE QUARTOS:")
print(f"   Correlação: {corr_quartos:.4f} ({forca} {direcao})")
print(f"   P-valor: {p_corr_quartos:.6f}")
print(f"   Resultado: {'✅ SIGNIFICATIVA' if p_corr_quartos < 0.05 else '❌ NÃO SIGNIFICATIVA'}")

print(f"\n4. QUALIDADE DO AR (NOX):")
print(f"   Correlação: {corr_nox:.4f} ({forca_nox} {direcao_nox})")
print(f"   P-valor: {p_corr_nox:.6f}")
print(f"   Resultado: {'✅ SIGNIFICATIVA' if p_corr_nox < 0.05 else '❌ NÃO SIGNIFICATIVA'}")

print("\n" + "="*80)
print("ANÁLISE DE HIPÓTESES CONCLUÍDA!")
print("Arquivo gerado: hipoteses_comparativas_completas.png")
print("="*80)