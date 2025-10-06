import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Carregar dados
df = pd.read_csv('HousingData.csv')

print("Gerando SLIDE 6: Heatmap de Correlações COMPLETO...")

# Configurar estilo
plt.style.use('default')
plt.figure(figsize=(14, 12))

# Matriz de correlação COMPLETA (sem máscara)
corr_matrix = df.corr()

# Heatmap COMPLETO
sns.heatmap(corr_matrix, 
            annot=True,           # Mostrar valores
            cmap='RdBu_r',        # Escala azul-branco-vermelho
            center=0,             # Centro em zero
            fmt='.2f',            # 2 casas decimais
            square=True,          # Células quadradas
            linewidths=0.5,       # Linhas entre células
            cbar_kws={'label': 'Força da Correlação'},
            annot_kws={'size': 8})  # Texto menor para caber melhor

plt.title('SLIDE 6: A REDE DE CONEXÕES - Como Tudo se Relaciona\n🕸️ Matriz Completa de Correlações - Dataset Boston Housing', 
          fontsize=16, fontweight='bold', pad=20)

# Adicionar legendas explicativas
plt.figtext(0.02, 0.95, '🔴 Vermelho: Correlação Negativa', fontsize=12, color='red', fontweight='bold')
plt.figtext(0.02, 0.92, '🔵 Azul: Correlação Positiva', fontsize=12, color='blue', fontweight='bold')
plt.figtext(0.02, 0.89, '⚪ Branco: Sem Correlação', fontsize=12, color='black', fontweight='bold')

# Destacar correlações importantes
plt.figtext(0.02, 0.15, '🎯 DESCOBERTAS IMPORTANTES:', fontsize=12, fontweight='bold')
plt.figtext(0.02, 0.12, '• LSTAT vs MEDV: -0.74 (Status determina preço)', fontsize=11)
plt.figtext(0.02, 0.09, '• RM vs MEDV: +0.70 (Mais quartos = Mais valor)', fontsize=11)
plt.figtext(0.02, 0.06, '• CRIM vs MEDV: -0.39 (Crime reduz valor)', fontsize=11)
plt.figtext(0.02, 0.03, '• NOX vs DIS: -0.77 (Poluição vs Distância)', fontsize=11)

plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('slide6_correlacoes_pares_COMPLETO.png', dpi=300, bbox_inches='tight')
plt.show()

print("✅ Gráfico SLIDE 6 COMPLETO gerado com sucesso!")
print("📁 Arquivo salvo: slide6_correlacoes_pares_COMPLETO.png")