import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Carregar dados
df = pd.read_csv('HousingData.csv')

print("Corrigindo gráficos conforme requisitos da atividade...")

# =============================================================================
# CORREÇÃO 1: SLIDE 3 - Distribuições com linhas de tendência central
# =============================================================================

print("\n1. Corrigindo SLIDE 3: Distribuições com medidas centrais...")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('SLIDE 3: CONCENTRAÇÃO E DISTRIBUIÇÃO - Análise de Todas as Colunas Numéricas', 
             fontsize=20, fontweight='bold', y=0.98)

# Selecionar principais variáveis numéricas para mostrar
principais = ['MEDV', 'CRIM', 'RM', 'LSTAT', 'NOX', 'AGE']
cores = ['gold', 'crimson', 'skyblue', 'purple', 'green', 'brown']

for i, (var, cor) in enumerate(zip(principais, cores)):
    ax = axes[i//3, i%3]
    
    # Histograma
    ax.hist(df[var], bins=25, alpha=0.7, color=cor, edgecolor='black', density=True)
    
    # Linhas de tendência central
    media = df[var].mean()
    mediana = df[var].median()
    
    ax.axvline(media, color='red', linestyle='--', linewidth=2, alpha=0.8, label=f'Média: {media:.2f}')
    ax.axvline(mediana, color='blue', linestyle='-', linewidth=2, alpha=0.8, label=f'Mediana: {mediana:.2f}')
    
    # Personalização
    ax.set_title(f'{var}\nDistribuição com Medidas Centrais', fontsize=12, fontweight='bold')
    ax.set_xlabel('Valores')
    ax.set_ylabel('Densidade')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('slide3_distribuicoes_CORRIGIDO.png', dpi=300, bbox_inches='tight')
plt.show()

# =============================================================================
# CORREÇÃO 2: SLIDE 7 - Correlações entre TODOS os pares (não só MEDV)
# =============================================================================

print("\n2. Corrigindo SLIDE 7: Correlações entre TODOS os pares...")

# Calcular TODAS as correlações (não só com MEDV)
corr_matrix = df.corr()

# Extrair pares únicos (parte superior da matriz, excluindo diagonal)
pares_correlacoes = []
nomes_vars = corr_matrix.columns

for i in range(len(nomes_vars)):
    for j in range(i+1, len(nomes_vars)):
        var1 = nomes_vars[i]
        var2 = nomes_vars[j]
        corr_valor = corr_matrix.iloc[i, j]
        pares_correlacoes.append({
            'Par': f'{var1} ↔ {var2}',
            'Correlacao': corr_valor,
            'Abs_Corr': abs(corr_valor)
        })

# Converter para DataFrame e ordenar por força
df_pares = pd.DataFrame(pares_correlacoes)
df_pares = df_pares.sort_values('Abs_Corr', ascending=False)

# Pegar top 10 correlações mais fortes entre TODOS os pares
top_10_pares = df_pares.head(10)

plt.figure(figsize=(16, 10))

# Cores por direção
cores = ['red' if x < 0 else 'blue' for x in top_10_pares['Correlacao']]

# Gráfico horizontal
bars = plt.barh(range(len(top_10_pares)), top_10_pares['Correlacao'], 
                color=cores, alpha=0.7, edgecolor='black')

# Personalizar
plt.yticks(range(len(top_10_pares)), top_10_pares['Par'], fontsize=11)
plt.xlabel('Correlação', fontsize=12, fontweight='bold')
plt.title('SLIDE 7: CORRELAÇÃO ENTRE PARES DE COLUNAS NUMÉRICAS\n🔗 Top 10 Correlações Mais Fortes Entre Todas as Variáveis', 
          fontsize=16, fontweight='bold', pad=20)

# Adicionar valores nas barras
for i, (bar, valor) in enumerate(zip(bars, top_10_pares['Correlacao'])):
    width = bar.get_width()
    plt.text(width + (0.02 if width > 0 else -0.02), bar.get_y() + bar.get_height()/2, 
             f'{valor:.3f}', ha='left' if width > 0 else 'right', va='center', 
             fontweight='bold', fontsize=10)

# Linhas de referência
plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
plt.axvline(x=0.3, color='green', linestyle='--', alpha=0.5, label='Fraca (±0.3)')
plt.axvline(x=-0.3, color='green', linestyle='--', alpha=0.5)
plt.axvline(x=0.5, color='orange', linestyle='--', alpha=0.5, label='Moderada (±0.5)')
plt.axvline(x=-0.5, color='orange', linestyle='--', alpha=0.5)
plt.axvline(x=0.7, color='red', linestyle='--', alpha=0.5, label='Forte (±0.7)')
plt.axvline(x=-0.7, color='red', linestyle='--', alpha=0.5)

# Adicionar análise
plt.figtext(0.02, 0.95, '📊 ANÁLISE COMPLETA DE PARES:', fontsize=12, fontweight='bold')
plt.figtext(0.02, 0.92, f'• Total de pares analisados: {len(df_pares)}', fontsize=10)
plt.figtext(0.02, 0.89, f'• Correlações fortes (>0.7): {len(df_pares[df_pares["Abs_Corr"] > 0.7])}', fontsize=10)
plt.figtext(0.02, 0.86, f'• Correlações moderadas (0.5-0.7): {len(df_pares[(df_pares["Abs_Corr"] > 0.5) & (df_pares["Abs_Corr"] <= 0.7)])}', fontsize=10)

plt.legend(loc='lower right')
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('slide7_correlacoes_pares_CORRIGIDO.png', dpi=300, bbox_inches='tight')
plt.show()

print("\n✅ Correções concluídas!")
print("📁 Arquivos gerados:")
print("  - slide3_distribuicoes_CORRIGIDO.png")
print("  - slide7_correlacoes_pares_CORRIGIDO.png")

print("\n📋 Status dos gráficos:")
print("✅ SLIDE 4 (Quartis): Já estava correto - boxplots são perfeitos")
print("✅ SLIDE 5 (Rio Charles): Já estava correto - análise de moda categórica")
print("🔧 SLIDE 3: CORRIGIDO - Adicionado linhas de média/mediana")
print("🔧 SLIDE 7: CORRIGIDO - Agora mostra correlações entre TODOS os pares")