# ===================================================================
# ANÁLISE DE MODA - VARIÁVEL CATEGÓRICA CHAS
# Dataset: Boston Housing
# Versão corrigida para tratar valores ausentes
# ===================================================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

print("="*80)
print("ANÁLISE DE MODA - VARIÁVEL CATEGÓRICA CHAS")
print("Dataset: Boston Housing")
print("="*80)

# Carregar dados
try:
    df = pd.read_csv('HousingData.csv')
    print("✅ Dataset carregado com sucesso!")
    print(f"   → Dimensões originais: {df.shape}")
except FileNotFoundError:
    print("❌ Erro: Arquivo 'HousingData.csv' não encontrado!")
    exit()

# Verificar CHAS
print(f"\n{'='*60}")
print("EXAME DA VARIÁVEL CHAS")
print("="*60)

print("📊 Informações iniciais sobre CHAS:")
print(f"   → Valores únicos (com NaN): {sorted(df['CHAS'].dropna().unique())}")
print(f"   → Total de valores ausentes: {df['CHAS'].isnull().sum()}")
print(f"   → Total de observações: {len(df)}")

# Remover valores ausentes de CHAS
df_clean = df.dropna(subset=['CHAS']).copy()
print(f"   → Observações após limpeza: {len(df_clean)}")

# Converter para inteiro para garantia
df_clean['CHAS'] = df_clean['CHAS'].astype(int)

print(f"   → Valores únicos (limpos): {sorted(df_clean['CHAS'].unique())}")
print(f"   ✅ Variável CHAS limpa e pronta para análise")

# ANÁLISE DE MODA
print(f"\n{'='*70}")
print("ANÁLISE DE MODA: CHAS (Proximidade ao Rio Charles)")
print("="*70)

# Calcular frequências
frequencias = df_clean['CHAS'].value_counts().sort_index()
total = len(df_clean)

print("📊 ESTATÍSTICAS BÁSICAS:")
print(f"   → Total de observações válidas: {total}")
print(f"   → Valores únicos: {df_clean['CHAS'].nunique()}")
print(f"   → Valores ausentes removidos: {df['CHAS'].isnull().sum()}")

# Tabela de frequências
print("\n📋 TABELA DE FREQUÊNCIAS:")
print("-" * 60)
print(f"{'Valor':<8} {'Significado':<25} {'Frequência':<12} {'Percentual':<12}")
print("-" * 60)

for valor in sorted(frequencias.index):
    freq = frequencias[valor]
    pct = (freq / total) * 100
    significado = "Longe do Rio Charles" if valor == 0 else "Próximo ao Rio Charles"
    print(f"{valor:<8} {significado:<25} {freq:<12} {pct:<11.1f}%")

print("-" * 60)

# Identificar a moda
moda = df_clean['CHAS'].mode()[0]
freq_moda = frequencias[moda]
pct_moda = (freq_moda / total) * 100

print("\n🎯 MODA IDENTIFICADA:")
print(f"   → Valor da moda: {moda}")
print(f"   → Significado: {'Longe do Rio Charles' if moda == 0 else 'Próximo ao Rio Charles'}")
print(f"   → Frequência: {freq_moda} bairros")
print(f"   → Percentual: {pct_moda:.1f}% do total")

# Interpretação
print("\n💡 INTERPRETAÇÃO DA MODA:")
if moda == 0:
    print("   → A MAIORIA ABSOLUTA dos bairros fica LONGE do Rio Charles")
    print("   → Proximidade ao rio é uma característica RARA em Boston")
    print(f"   → Apenas {(100-pct_moda):.1f}% dos bairros têm essa localização privilegiada")
    print("   → Isso sugere ESCASSEZ e potencial PREMIUM no valor dos imóveis")
else:
    print("   → A maioria dos bairros fica PRÓXIMA do Rio Charles")
    print("   → Proximidade ao rio é uma característica COMUM em Boston")

# Estatísticas complementares
menor_freq = frequencias.min()
maior_freq = frequencias.max()
razao_concentracao = maior_freq / menor_freq

print("\n📈 ESTATÍSTICAS COMPLEMENTARES:")
print(f"   → Categoria menos frequente: {menor_freq} bairros")
print(f"   → Categoria mais frequente: {maior_freq} bairros")
print(f"   → Razão de concentração: {razao_concentracao:.1f}:1")

grau = 'Alto' if razao_concentracao > 5 else 'Moderado' if razao_concentracao > 2 else 'Baixo'
print(f"   → Grau de desbalanceamento: {grau}")

# VISUALIZAÇÃO
print(f"\n{'='*50}")
print("GERANDO VISUALIZAÇÃO DA MODA")
print("="*50)

plt.style.use('default')
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Dados para visualização
labels = ['Longe do Rio Charles\\n(CHAS = 0)', 'Próximo ao Rio Charles\\n(CHAS = 1)']
cores = ['lightcoral', 'lightblue']

# Gráfico 1: Barras
bars = ax1.bar(labels, frequencias.values, color=cores, alpha=0.8, 
               edgecolor='black', linewidth=1.5)

# Valores nas barras
for i, bar in enumerate(bars):
    height = bar.get_height()
    pct = (height/total)*100
    ax1.text(bar.get_x() + bar.get_width()/2., height + 8,
            f'{int(height)} bairros\\n({pct:.1f}%)', 
            ha='center', va='bottom', fontweight='bold', fontsize=11)

# Destacar a moda
bars[moda].set_edgecolor('red')
bars[moda].set_linewidth(4)

ax1.set_title('ANÁLISE DE MODA: CHAS\\n🎯 Proximidade ao Rio Charles', 
              fontsize=14, fontweight='bold')
ax1.set_ylabel('Número de Bairros', fontweight='bold')
ax1.grid(True, alpha=0.3, axis='y')

# Linha da moda
ax1.axhline(y=freq_moda, color='red', linestyle='--', alpha=0.7, 
            label=f'Moda: {freq_moda} bairros', linewidth=2)
ax1.legend(fontsize=10)

# Anotação da moda
categoria_moda = "Longe do Rio" if moda == 0 else "Próximo ao Rio"
ax1.text(0.5, 0.95, f'MODA = {moda} ({categoria_moda})', 
         transform=ax1.transAxes, ha='center', va='top',
         bbox={'boxstyle': "round,pad=0.3", 'facecolor': "yellow", 'alpha': 0.8},
         fontweight='bold', fontsize=12)

# Gráfico 2: Pizza
wedges, _, _ = ax2.pie(frequencias.values, labels=labels, 
                       colors=cores, autopct='%1.1f%%', 
                       startangle=90, explode=(0, 0.1),
                       textprops={'fontweight': 'bold'})

ax2.set_title('Distribuição Proporcional\\nCHAS (Proximidade ao Rio Charles)', 
              fontsize=14, fontweight='bold')

# Destacar fatia da moda
wedges[moda].set_edgecolor('red')
wedges[moda].set_linewidth(4)

# Configurações gerais
fig.suptitle('ANÁLISE DE MODA - VARIÁVEL CATEGÓRICA CHAS\\nDataset Boston Housing', 
             fontsize=16, fontweight='bold', y=0.98)

# Rodapé informativo
caracteristica = "Comum" if pct_moda > 50 else "Rara"
fig.text(0.5, 0.02, 
         f'📊 RESULTADO: Moda = {moda} ({"Longe" if moda == 0 else "Próximo"} do Rio Charles) | '
         f'Frequência: {freq_moda} bairros ({pct_moda:.1f}%) | '
         f'Característica {caracteristica} em Boston', 
         ha='center', fontsize=11, style='italic', fontweight='bold',
         bbox={'boxstyle': "round,pad=0.3", 'facecolor': "lightgray", 'alpha': 0.8})

plt.tight_layout()
plt.subplots_adjust(top=0.9, bottom=0.15)
plt.savefig('moda_CHAS_final.png', dpi=300, bbox_inches='tight')
plt.show()

# RESUMO FINAL
print(f"\n{'='*80}")
print("RESUMO DA ANÁLISE DE MODA")
print("="*80)
print("✅ Análise concluída com sucesso!")
print("📊 Variável analisada: CHAS (Proximidade ao Rio Charles)")
print(f"🎯 Moda identificada: {moda} ({'Longe' if moda == 0 else 'Próximo'} do Rio)")
print(f"📈 Frequência da moda: {freq_moda} bairros ({pct_moda:.1f}%)")
print(f"💡 Interpretação: {'Proximidade ao rio é RARA' if moda == 0 else 'Proximidade ao rio é COMUM'}")
print("📁 Gráfico salvo: moda_CHAS_final.png")

print(f"\n🎯 CONCLUSÃO PARA A ATIVIDADE:")
print(f"   → CHAS é a única variável categórica do dataset")
print(f"   → A moda é {moda} ({'longe' if moda == 0 else 'próximo'} do Rio Charles)")
print(f"   → Representa {pct_moda:.1f}% dos bairros de Boston")
print(f"   → Confirma que proximidade ao rio é uma característica rara e valiosa")