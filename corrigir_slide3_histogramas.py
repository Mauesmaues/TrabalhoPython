import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Carregar dados
df = pd.read_csv('HousingData.csv')

print("Corrigindo SLIDE 3: Histogramas com linhas de tendência central...")

# Configurar estilo
plt.style.use('default')
sns.set_palette("husl")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('SLIDE 3: PRIMEIRA IMPRESSÃO - O que os Números nos Contam\n🎭 Cada Variável tem sua Personalidade', 
             fontsize=20, fontweight='bold', y=0.98)

# Principais variáveis para análise
principais = ['MEDV', 'CRIM', 'RM', 'LSTAT', 'NOX', 'AGE']
titulos = ['💰 Preços dos Imóveis\n"A grande diversidade"', 
           '🚔 Taxa de Criminalidade\n"Poucos bairros muito perigosos"', 
           '🏠 Quartos por Casa\n"Boston tinha casas grandes!"',
           '👥 População Baixo Status\n"Clara divisão social"',
           '🌫️ Poluição do Ar\n"Qualidade de vida variável"',
           '🏚️ Idade dos Imóveis\n"História vs Modernidade"']

cores = ['gold', 'crimson', 'skyblue', 'purple', 'green', 'brown']

for i, (col, titulo, cor) in enumerate(zip(principais, titulos, cores)):
    row, col_idx = i // 3, i % 3
    ax = axes[row, col_idx]
    
    # Histograma
    ax.hist(df[col].dropna(), bins=25, alpha=0.7, color=cor, edgecolor='black')
    
    # Calcular estatísticas
    media = df[col].mean()
    mediana = df[col].median()
    
    # ADICIONAR LINHAS DE TENDÊNCIA CENTRAL
    # Linha da média (vermelha, sólida)
    ax.axvline(media, color='red', linestyle='-', linewidth=2, alpha=0.8, 
               label=f'Média: {media:.1f}')
    
    # Linha da mediana (azul, tracejada)
    ax.axvline(mediana, color='blue', linestyle='--', linewidth=2, alpha=0.8, 
               label=f'Mediana: {mediana:.1f}')
    
    # Configurações do gráfico
    ax.set_title(titulo, fontsize=14, fontweight='bold')
    ax.set_xlabel('Valores')
    ax.set_ylabel('Frequência')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper right', fontsize=10)
    
    # Adicionar texto explicativo se média ≠ mediana
    if abs(media - mediana) > 0.1 * media:  # Se diferença > 10%
        if media > mediana:
            assimetria = "→ Assimétrica à direita"
        else:
            assimetria = "← Assimétrica à esquerda"
        ax.text(0.02, 0.98, assimetria, transform=ax.transAxes, 
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))

plt.tight_layout()
plt.savefig('slide3_distribuicoes_numericas_CORRIGIDO.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ SLIDE 3 corrigido com linhas de tendência central!")
print("📊 Adicionadas:")
print("  🔴 Linha vermelha sólida = MÉDIA")
print("  🔵 Linha azul tracejada = MEDIANA") 
print("  📈 Indicadores de assimetria quando relevante")
print("📁 Arquivo salvo: slide3_distribuicoes_numericas_CORRIGIDO.png")