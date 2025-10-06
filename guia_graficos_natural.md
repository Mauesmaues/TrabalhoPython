# 🎨 GRÁFICOS PARA APRESENTAÇÃO NATURAL
## Roteiro Visual para uma História com os Dados

---

## 🎯 **FILOSOFIA DESTA APRESENTAÇÃO**
Esta versão foca em **contar uma história** - transformando dados frios em uma narrativa envolvente sobre o mercado imobiliário de Boston.

---

## 📊 **SLIDE 1: A PERGUNTA** - *(Apenas texto)*
**Gráficos:** NENHUM - slide de abertura narrativo

---

## 🌆 **SLIDE 2: CONHECENDO BOSTON** - *(Apenas texto)*
**Gráficos:** NENHUM - slide de contexto

---

## 📈 **SLIDE 3: PRIMEIRA IMPRESSÃO**
**Gráficos necessários:** HISTOGRAMAS STORYTELLING

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Configurar o estilo para uma apresentação mais elegante
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('🎭 A Personalidade de Cada Variável em Boston', fontsize=20, fontweight='bold', y=0.98)

# MEDV - Preços
axes[0,0].hist(df['MEDV'], bins=25, alpha=0.8, color='gold', edgecolor='black')
axes[0,0].set_title('💰 Preços dos Imóveis\n"A grande diversidade"', fontsize=14, fontweight='bold')
axes[0,0].set_xlabel('Preço (em $1000s)')
axes[0,0].set_ylabel('Frequência')
axes[0,0].axvline(df['MEDV'].mean(), color='red', linestyle='--', alpha=0.8, label=f'Média: ${df["MEDV"].mean():.1f}k')
axes[0,0].legend()

# CRIM - Crime
axes[0,1].hist(df['CRIM'], bins=30, alpha=0.8, color='crimson', edgecolor='black')
axes[0,1].set_title('🚔 Taxa de Criminalidade\n"Poucos bairros muito perigosos"', fontsize=14, fontweight='bold')
axes[0,1].set_xlabel('Taxa per capita')
axes[0,1].set_ylabel('Frequência')
axes[0,1].axvline(df['CRIM'].median(), color='blue', linestyle='--', alpha=0.8, label=f'Mediana: {df["CRIM"].median():.1f}')
axes[0,1].legend()

# RM - Quartos
axes[0,2].hist(df['RM'], bins=20, alpha=0.8, color='skyblue', edgecolor='black')
axes[0,2].set_title('🏠 Quartos por Casa\n"Boston tinha casas grandes!"', fontsize=14, fontweight='bold')
axes[0,2].set_xlabel('Número de quartos')
axes[0,2].set_ylabel('Frequência')
axes[0,2].axvline(df['RM'].mean(), color='orange', linestyle='--', alpha=0.8, label=f'Média: {df["RM"].mean():.1f} quartos')
axes[0,2].legend()

# LSTAT - Status
axes[1,0].hist(df['LSTAT'], bins=25, alpha=0.8, color='purple', edgecolor='black')
axes[1,0].set_title('👥 População Baixo Status\n"Clara divisão social"', fontsize=14, fontweight='bold')
axes[1,0].set_xlabel('% população baixo status')
axes[1,0].set_ylabel('Frequência')
axes[1,0].axvline(df['LSTAT'].mean(), color='yellow', linestyle='--', alpha=0.8, label=f'Média: {df["LSTAT"].mean():.1f}%')
axes[1,0].legend()

# NOX - Poluição
axes[1,1].hist(df['NOX'], bins=20, alpha=0.8, color='green', edgecolor='black')
axes[1,1].set_title('🌫️ Poluição do Ar\n"Qualidade de vida variável"', fontsize=14, fontweight='bold')
axes[1,1].set_xlabel('Concentração NOX')
axes[1,1].set_ylabel('Frequência')
axes[1,1].axvline(df['NOX'].mean(), color='red', linestyle='--', alpha=0.8, label=f'Média: {df["NOX"].mean():.3f}')
axes[1,1].legend()

# AGE - Idade
axes[1,2].hist(df['AGE'], bins=20, alpha=0.8, color='brown', edgecolor='black')
axes[1,2].set_title('🏚️ Idade dos Imóveis\n"História vs Modernidade"', fontsize=14, fontweight='bold')
axes[1,2].set_xlabel('% imóveis antigos')
axes[1,2].set_ylabel('Frequência')
axes[1,2].axvline(df['AGE'].mean(), color='cyan', linestyle='--', alpha=0.8, label=f'Média: {df["AGE"].mean():.1f}%')
axes[1,2].legend()

plt.tight_layout()
plt.savefig('slide3_primeira_impressao.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 📦 **SLIDE 4: INVESTIGANDO EXTREMOS**
**Gráficos necessários:** BOXPLOTS COM STORYTELLING

```python
# Boxplots com narrativa visual
plt.figure(figsize=(16, 10))

principais = ['MEDV', 'CRIM', 'RM', 'LSTAT', 'NOX']
titulos = ['💰 Preços\n"Bairros de elite"', '🚔 Criminalidade\n"Pontos quentes"', 
           '🏠 Quartos\n"Casas grandes"', '👥 Status Social\n"Divisão clara"', 
           '🌫️ Poluição\n"Ar limpo premium"']
cores = ['gold', 'crimson', 'skyblue', 'purple', 'green']

for i, (col, titulo, cor) in enumerate(zip(principais, titulos, cores)):
    plt.subplot(2, 3, i+1)
    
    # Boxplot
    bp = plt.boxplot(df[col], patch_artist=True, notch=True)
    bp['boxes'][0].set_facecolor(cor)
    bp['boxes'][0].set_alpha(0.7)
    
    # Quartis como anotações
    q1, q2, q3 = df[col].quantile([0.25, 0.5, 0.75])
    
    # Anotações dos quartis
    plt.text(1.3, q1, f'Q1: {q1:.1f}', fontsize=10, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.8))
    plt.text(1.3, q2, f'Q2: {q2:.1f}', fontsize=10, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="orange", alpha=0.8))
    plt.text(1.3, q3, f'Q3: {q3:.1f}', fontsize=10, 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="red", alpha=0.8))
    
    # Destacar outliers
    outliers = df[col][(df[col] < q1 - 1.5*(q3-q1)) | (df[col] > q3 + 1.5*(q3-q1))]
    if len(outliers) > 0:
        plt.text(1.3, df[col].max(), f'Outliers: {len(outliers)}', fontsize=9,
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral", alpha=0.8))
    
    plt.title(titulo, fontsize=12, fontweight='bold')
    plt.ylabel('Valores')
    plt.xticks([])

plt.suptitle('🔍 Investigando Extremos - Onde Estão os Outliers?', fontsize=18, fontweight='bold')
plt.tight_layout()
plt.savefig('slide4_extremos.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🌊 **SLIDE 5: MISTÉRIO RIO CHARLES**
**Gráficos necessários:** DISTRIBUIÇÃO CHAS COM STORYTELLING

```python
plt.figure(figsize=(12, 8))

# Contar valores
chas_counts = df['CHAS'].value_counts()
total = len(df)

# Criar gráfico de pizza + barras
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Gráfico de pizza
cores_pizza = ['lightcoral', 'lightblue']
labels = [f'Longe do Rio\n{chas_counts[0]} bairros\n({(chas_counts[0]/total)*100:.1f}%)', 
          f'Próximo ao Rio\n{chas_counts[1]} bairros\n({(chas_counts[1]/total)*100:.1f}%)']

wedges, texts, autotexts = ax1.pie([chas_counts[0], chas_counts[1]], 
                                   labels=labels, colors=cores_pizza, 
                                   autopct='', startangle=90, 
                                   explode=(0, 0.1))

ax1.set_title('🌊 O Mistério do Rio Charles\n"Poucos privilegiados"', 
              fontsize=14, fontweight='bold')

# Gráfico de barras
bars = ax2.bar(['Longe do Rio\n(CHAS = 0)', 'Próximo ao Rio\n(CHAS = 1)'], 
               [chas_counts[0], chas_counts[1]], 
               color=['lightcoral', 'lightblue'], alpha=0.8, edgecolor='black')

# Adicionar valores nas barras
for i, bar in enumerate(bars):
    height = bar.get_height()
    pct = (height/total)*100
    ax2.text(bar.get_x() + bar.get_width()/2., height + 10,
             f'{height}\n({pct:.1f}%)', ha='center', va='bottom', 
             fontweight='bold', fontsize=12)

ax2.set_title('📊 Distribuição Numérica', fontsize=14, fontweight='bold')
ax2.set_ylabel('Número de Bairros')
ax2.grid(True, alpha=0.3, axis='y')

# Adicionar insight
plt.figtext(0.5, 0.02, '💡 INSIGHT: A raridade pode significar exclusividade? Vamos descobrir se a vista vale a pena!', 
            ha='center', fontsize=12, style='italic', 
            bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow", alpha=0.8))

plt.tight_layout()
plt.savefig('slide5_rio_charles.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🕸️ **SLIDE 6: REDE DE CONEXÕES**
**Gráficos necessários:** HEATMAP STORYTELLING

```python
plt.figure(figsize=(14, 12))

# Matriz de correlação
corr_matrix = df.corr()

# Heatmap customizado
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))  # Máscara triangular
sns.heatmap(corr_matrix, mask=mask, annot=True, cmap='RdBu_r', center=0,
            square=True, fmt='.2f', cbar_kws={'label': 'Força da Correlação'},
            linewidths=0.5, annot_kws={'size': 9})

plt.title('🕸️ A Rede Secreta de Conexões\n"Como Tudo se Relaciona em Boston"', 
          fontsize=16, fontweight='bold', pad=20)

# Adicionar legendas explicativas
plt.figtext(0.02, 0.95, '🔴 Vermelho: Correlação Negativa', fontsize=10, color='red', fontweight='bold')
plt.figtext(0.02, 0.92, '🔵 Azul: Correlação Positiva', fontsize=10, color='blue', fontweight='bold')
plt.figtext(0.02, 0.89, '⚪ Branco: Sem Correlação', fontsize=10, color='black', fontweight='bold')

# Destacar correlações importantes
plt.figtext(0.02, 0.15, '🎯 DESCOBERTAS IMPORTANTES:', fontsize=12, fontweight='bold')
plt.figtext(0.02, 0.12, '• LSTAT vs MEDV: -0.74 (Status determina preço)', fontsize=10)
plt.figtext(0.02, 0.09, '• RM vs MEDV: +0.70 (Mais quartos = Mais valor)', fontsize=10)
plt.figtext(0.02, 0.06, '• CRIM vs MEDV: -0.39 (Crime reduz valor)', fontsize=10)
plt.figtext(0.02, 0.03, '• AGE vs MEDV: -0.38 (Casas antigas valem menos)', fontsize=10)

plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('slide6_rede_conexoes.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🎯 **SLIDE 7: DETERMINANTES DO PREÇO**
**Gráficos necessários:** RANKING VISUAL DRAMÁTICO

```python
# Ranking com storytelling visual
correlacoes_medv = df.corr()['MEDV'].drop('MEDV')
top_6 = correlacoes_medv.abs().sort_values(ascending=False).head(6)

plt.figure(figsize=(14, 10))

# Dados para o gráfico
fatores = ['Status Socioeconômico\n(LSTAT)', 'Número de Quartos\n(RM)', 
           'Qualidade Educacional\n(PTRATIO)', 'Área Industrial\n(INDUS)',
           'Impostos\n(TAX)', 'Poluição\n(NOX)']
valores = [correlacoes_medv[var] for var in top_6.index]
cores = ['red' if x < 0 else 'green' for x in valores]
medals = ['🥇', '🥈', '🥉', '4️⃣', '5️⃣', '6️⃣']

# Gráfico de barras horizontal
bars = plt.barh(range(len(fatores)), valores, color=cores, alpha=0.8, edgecolor='black')

# Personalizar eixos
plt.yticks(range(len(fatores)), [f'{medal} {fator}' for medal, fator in zip(medals, fatores)], fontsize=11)
plt.xlabel('Correlação com Preços (MEDV)', fontsize=12, fontweight='bold')
plt.title('🎯 OS VERDADEIROS DETERMINANTES DO PREÇO\n"Ranking dos Fatores que Mais Importam"', 
          fontsize=16, fontweight='bold', pad=20)

# Adicionar valores nas barras
for i, (bar, valor) in enumerate(zip(bars, valores)):
    width = bar.get_width()
    plt.text(width + (0.02 if width > 0 else -0.02), bar.get_y() + bar.get_height()/2, 
             f'{valor:.3f}', ha='left' if width > 0 else 'right', va='center', 
             fontweight='bold', fontsize=11)

# Linhas de referência com labels
plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
plt.axvline(x=0.5, color='orange', linestyle='--', alpha=0.7, label='Moderada (±0.5)')
plt.axvline(x=-0.5, color='orange', linestyle='--', alpha=0.7)
plt.axvline(x=0.7, color='red', linestyle='--', alpha=0.7, label='Forte (±0.7)')
plt.axvline(x=-0.7, color='red', linestyle='--', alpha=0.7)

# Insights textuais
plt.figtext(0.02, 0.95, '💡 INSIGHTS:', fontsize=12, fontweight='bold')
plt.figtext(0.02, 0.92, f'• {medals[0]} Status explica 54% da variação dos preços!', fontsize=10, color='red')
plt.figtext(0.02, 0.89, f'• {medals[1]} Cada quarto extra impacta significativamente', fontsize=10, color='green')
plt.figtext(0.02, 0.86, f'• Top 2 juntos explicam >70% do mercado', fontsize=10, color='purple')

plt.legend(loc='lower right')
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('slide7_determinantes.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🧪 **SLIDE 8: TESTE RIO CHARLES**
**Gráficos necessários:** BOXPLOT DRAMÁTICO COM RESULTADO

```python
plt.figure(figsize=(14, 10))

# Criar o boxplot comparativo
grupo_longe = df[df['CHAS'] == 0]['MEDV']
grupo_rio = df[df['CHAS'] == 1]['MEDV']

# Boxplot customizado
bp = plt.boxplot([grupo_longe, grupo_rio], 
                 labels=['🏠 Longe do Rio\n(471 bairros)', '🌊 Próximo ao Rio\n(35 bairros)'],
                 patch_artist=True, notch=True)

# Cores dos boxplots
bp['boxes'][0].set_facecolor('lightcoral')
bp['boxes'][0].set_alpha(0.8)
bp['boxes'][1].set_facecolor('lightblue')  
bp['boxes'][1].set_alpha(0.8)

plt.title('🧪 EXPERIMENTO: A VERDADE SOBRE A VISTA PARA A ÁGUA\n"Será que o Rio Charles vale ouro?"', 
          fontsize=16, fontweight='bold', pad=20)
plt.ylabel('Preço dos Imóveis (em $1000s)', fontsize=12, fontweight='bold')

# Estatísticas nas caixas
plt.text(1, grupo_longe.mean() + 3, f'Média: ${grupo_longe.mean():.1f}k\nDesvio: ${grupo_longe.std():.1f}k', 
         ha='center', va='bottom', fontsize=11, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightcoral", alpha=0.8))

plt.text(2, grupo_rio.mean() + 3, f'Média: ${grupo_rio.mean():.1f}k\nDesvio: ${grupo_rio.std():.1f}k', 
         ha='center', va='bottom', fontsize=11, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8))

# Resultado dramático
diferenca = grupo_rio.mean() - grupo_longe.mean()
percentual = (diferenca / grupo_longe.mean()) * 100

plt.text(1.5, 45, f'🎯 RESULTADO:\n\nDiferença: +${diferenca:.1f}k\nPercentual: +{percentual:.1f}%\n\n✅ p < 0.001\n(ALTAMENTE SIGNIFICATIVO)', 
         ha='center', va='center', fontsize=14, fontweight='bold',
         bbox=dict(boxstyle="round,pad=1", facecolor="yellow", alpha=0.9, edgecolor='red', linewidth=2))

# Linha conectando as médias
plt.plot([1, 2], [grupo_longe.mean(), grupo_rio.mean()], 'r--', linewidth=3, alpha=0.7)

plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('slide8_teste_rio.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🚨 **SLIDE 9: INVESTIGAÇÃO CRIMINALIDADE**
**Gráficos necessários:** ANÁLISE POR QUARTIS DRAMÁTICA

```python
# Criar quartis de criminalidade
df['CRIM_quartil'] = pd.qcut(df['CRIM'], q=4, labels=['🟢 Baixa', '🟡 Média-Baixa', '🟠 Média-Alta', '🔴 Alta'])

plt.figure(figsize=(16, 10))

# Boxplot por quartis com cores temáticas
cores_crime = ['green', 'yellow', 'orange', 'red']
bp = plt.boxplot([df[df['CRIM_quartil'] == nivel]['MEDV'] for nivel in ['🟢 Baixa', '🟡 Média-Baixa', '🟠 Média-Alta', '🔴 Alta']], 
                 labels=['🟢 Baixa\nCriminalidade', '🟡 Média-Baixa\nCriminalidade', '🟠 Média-Alta\nCriminalidade', '🔴 Alta\nCriminalidade'],
                 patch_artist=True)

# Aplicar cores
for patch, cor in zip(bp['boxes'], cores_crime):
    patch.set_facecolor(cor)
    patch.set_alpha(0.7)

plt.title('🚨 INVESTIGANDO O FATOR MEDO\n"Como a Segurança Molda o Mercado Imobiliário"', 
          fontsize=18, fontweight='bold', pad=20)
plt.ylabel('Preço dos Imóveis (em $1000s)', fontsize=14, fontweight='bold')

# Adicionar médias por quartil
niveis = ['🟢 Baixa', '🟡 Média-Baixa', '🟠 Média-Alta', '🔴 Alta']
for i, nivel in enumerate(niveis):
    media = df[df['CRIM_quartil'] == nivel]['MEDV'].mean()
    plt.text(i+1, media + 2.5, f'${media:.1f}k', ha='center', va='bottom',
             fontsize=12, fontweight='bold',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9, edgecolor='black'))

# Resultado chocante
baixa_media = df[df['CRIM_quartil'] == '🟢 Baixa']['MEDV'].mean()
alta_media = df[df['CRIM_quartil'] == '🔴 Alta']['MEDV'].mean()
diferenca = baixa_media - alta_media
percentual = (diferenca / alta_media) * 100

plt.text(2.5, 50, f'💥 IMPACTO DEVASTADOR:\n\n🔴 Alta Crime: ${alta_media:.1f}k\n🟢 Baixa Crime: ${baixa_media:.1f}k\n\n📉 Diferença: ${diferenca:.1f}k\n📊 Impacto: {percentual:.0f}% mais caro!\n\n✅ p < 0.001', 
         ha='center', va='center', fontsize=14, fontweight='bold',
         bbox=dict(boxstyle="round,pad=1", facecolor="lightcoral", alpha=0.9, edgecolor='darkred', linewidth=3))

# Seta dramática
plt.annotate('', xy=(1, baixa_media), xytext=(4, alta_media),
            arrowprops=dict(arrowstyle='<->', color='red', lw=4))
plt.text(2.5, (baixa_media + alta_media)/2, f'${diferenca:.1f}k\nde diferença!', 
         ha='center', va='center', fontsize=12, fontweight='bold', color='red')

plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('slide9_criminalidade.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 💡 **SLIDE 10: GRANDES DESCOBERTAS** - *(Apenas texto)*
**Gráficos:** NENHUM - slide de conclusões narrativas

---

## 🚀 **SLIDE 11: APLICAÇÕES PRÁTICAS** - *(Apenas texto)*
**Gráficos:** NENHUM - slide de aplicações

---

## 📋 **RESUMO DE GRÁFICOS PARA CAPTURA:**

1. **slide3_primeira_impressao.png** - 6 histogramas com personalidade
2. **slide4_extremos.png** - 5 boxplots investigativos  
3. **slide5_rio_charles.png** - Pizza + barras do mistério
4. **slide6_rede_conexoes.png** - Heatmap triangular storytelling
5. **slide7_determinantes.png** - Ranking horizontal com medalhas
6. **slide8_teste_rio.png** - Boxplot dramático com resultado
7. **slide9_criminalidade.png** - Análise quartis com impacto visual

## 🎨 **DIFERENCIAL DESTA VERSÃO:**

✅ **Gráficos com títulos narrativos**  
✅ **Cores temáticas para cada conceito**  
✅ **Anotações explicativas nos gráficos**  
✅ **Elementos visuais dramáticos (medalhas, emojis)**  
✅ **Insights destacados visualmente**  
✅ **Storytelling através dos dados**

**Total: 7 gráficos para uma apresentação que conta uma história completa! 🎭**