# GUIA DE GRÁFICOS PARA OS SLIDES
## Instruções para Captura de Telas

---

## 📊 **SLIDE 1: INTRODUÇÃO**
**Gráficos necessários:** NENHUM
- Slide apenas textual com metodologia

---

## 📈 **SLIDE 2: ANÁLISE DESCRITIVA**
**Gráficos necessários:** 

### **Opção 1: Histogramas das principais variáveis**
```python
# Execute: analiseDeNormalidade.py
# Capture as telas dos histogramas de:
# - MEDV, CRIM, RM, AGE, NOX, DIS, B, LSTAT
```
**Como capturar:**
1. Execute `python analiseDeNormalidade.py`
2. Capture screenshot de 4-6 histogramas principais
3. Organize em montagem 2x3 ou 2x4

### **Opção 2: Resumo estatístico visual**
```python
# Código adicional para criar:
import matplotlib.pyplot as plt
import seaborn as sns

fig, axes = plt.subplots(2, 4, figsize=(20, 10))
principais = ['MEDV', 'CRIM', 'RM', 'AGE', 'NOX', 'DIS', 'B', 'LSTAT']

for i, col in enumerate(principais):
    ax = axes[i//4, i%4]
    df[col].hist(bins=20, ax=ax, alpha=0.7, color='skyblue', edgecolor='black')
    ax.set_title(f'{col}\nMédia: {df[col].mean():.2f}')
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('slide2_distribuicoes.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 📦 **SLIDE 3: ANÁLISE DE QUARTIS**
**Gráficos necessários:** BOXPLOTS

### **Gráfico principal:**
```python
# Execute o código modificado:
import matplotlib.pyplot as plt
import seaborn as sns

# Boxplots das principais variáveis
principais = ['MEDV', 'CRIM', 'RM', 'B', 'LSTAT']

plt.figure(figsize=(15, 8))
for i, col in enumerate(principais):
    plt.subplot(2, 3, i+1)
    sns.boxplot(y=df[col], color='lightcoral')
    
    # Adicionar quartis como texto
    q1, q2, q3 = df[col].quantile([0.25, 0.5, 0.75])
    plt.text(0.7, q1, f'Q1: {q1:.2f}', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.7))
    plt.text(0.7, q2, f'Q2: {q2:.2f}', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="orange", alpha=0.7))
    plt.text(0.7, q3, f'Q3: {q3:.2f}', fontsize=10, bbox=dict(boxstyle="round,pad=0.3", facecolor="red", alpha=0.7))
    
    plt.title(f'Quartis - {col}', fontweight='bold')
    plt.ylabel('Valores')

plt.tight_layout()
plt.savefig('slide3_quartis.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 👥 **SLIDE 4: COLUNAS CATEGÓRICAS**
**Gráficos necessários:** GRÁFICO DE BARRAS CHAS

### **Gráfico principal:**
```python
# Gráfico de barras para CHAS
plt.figure(figsize=(10, 6))

# Contar valores
chas_counts = df['CHAS'].value_counts()
cores = ['lightblue', 'orange']

# Gráfico de barras
bars = plt.bar(['Longe do Rio (0)', 'Próximo ao Rio (1)'], 
               [chas_counts[0], chas_counts[1]], 
               color=cores, alpha=0.8, edgecolor='black')

# Adicionar porcentagens nas barras
total = len(df)
for i, bar in enumerate(bars):
    height = bar.get_height()
    pct = (height/total)*100
    plt.text(bar.get_x() + bar.get_width()/2., height + 5,
             f'{height}\n({pct:.1f}%)', ha='center', va='bottom', fontweight='bold')

plt.title('Distribuição - Proximidade ao Rio Charles (CHAS)', fontsize=14, fontweight='bold')
plt.ylabel('Frequência')
plt.xlabel('Localização')
plt.grid(True, alpha=0.3, axis='y')

# Adicionar linha da moda
moda = df['CHAS'].mode()[0]
plt.axhline(y=chas_counts[moda], color='red', linestyle='--', alpha=0.7, label=f'Moda: {moda}')
plt.legend()

plt.tight_layout()
plt.savefig('slide4_categoricas.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🔗 **SLIDE 5: CORRELAÇÕES GERAIS**
**Gráficos necessários:** HEATMAP MATRIZ CORRELAÇÃO

### **Gráfico principal:**
```python
# Execute: correlaçãoPares.py
# OU use este código:

plt.figure(figsize=(12, 10))

# Matriz de correlação
corr_matrix = df.corr()

# Heatmap
sns.heatmap(corr_matrix, 
            annot=True,           # Mostrar valores
            cmap='RdBu_r',        # Escala azul-branco-vermelho
            center=0,             # Centro em zero
            fmt='.2f',            # 2 casas decimais
            square=True,          # Células quadradas
            linewidths=0.5,       # Linhas entre células
            cbar_kws={'label': 'Coeficiente de Correlação'})

plt.title('Matriz de Correlação - Dataset Boston Housing', fontsize=16, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('slide5_correlacoes_gerais.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🏠 **SLIDE 6: CORRELAÇÕES COM MEDV**
**Gráficos necessários:** GRÁFICO DE BARRAS + SCATTER PLOTS

### **Gráfico 1: Barras das correlações**
```python
# Execute: correlaçãoMEDV.py 
# OU use este código:

# Top 6 correlações com MEDV
correlacoes_medv = df.corr()['MEDV'].drop('MEDV')
top_6 = correlacoes_medv.abs().sort_values(ascending=False).head(6)

plt.figure(figsize=(12, 8))

# Cores: vermelho para negativo, azul para positivo
cores = ['red' if correlacoes_medv[var] < 0 else 'blue' for var in top_6.index]

# Gráfico de barras horizontal
bars = plt.barh(range(len(top_6)), [correlacoes_medv[var] for var in top_6], 
                color=cores, alpha=0.7, edgecolor='black')

# Personalizar
plt.yticks(range(len(top_6)), [f'{i+1}º {var}' for i, var in enumerate(top_6.index)])
plt.xlabel('Correlação com MEDV')
plt.title('Top 6 Correlações com Preços dos Imóveis (MEDV)', fontsize=14, fontweight='bold')

# Adicionar valores nas barras
for i, bar in enumerate(bars):
    width = bar.get_width()
    plt.text(width + (0.01 if width > 0 else -0.01), bar.get_y() + bar.get_height()/2, 
             f'{width:.3f}', ha='left' if width > 0 else 'right', va='center', fontweight='bold')

# Linhas de referência
plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
plt.axvline(x=0.3, color='green', linestyle='--', alpha=0.5, label='Fraca (±0.3)')
plt.axvline(x=-0.3, color='green', linestyle='--', alpha=0.5)
plt.axvline(x=0.5, color='orange', linestyle='--', alpha=0.5, label='Moderada (±0.5)')
plt.axvline(x=-0.5, color='orange', linestyle='--', alpha=0.5)
plt.axvline(x=0.7, color='red', linestyle='--', alpha=0.5, label='Forte (±0.7)')
plt.axvline(x=-0.7, color='red', linestyle='--', alpha=0.5)

plt.legend()
plt.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('slide6_correlacoes_medv.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🧪 **SLIDE 7: HIPÓTESE RIO CHARLES**
**Gráficos necessários:** BOXPLOT COMPARATIVO

### **Gráfico principal:**
```python
# Execute: hipóteses_comparativas.py
# OU use este código:

plt.figure(figsize=(10, 8))

# Boxplot comparativo
df.boxplot(column='MEDV', by='CHAS', ax=plt.gca(), 
           patch_artist=True, return_type='dict')

# Personalizar
plt.suptitle('')  # Remove título automático
plt.title('Hipótese: Proximidade ao Rio Charles vs Preços\nTeste t: p < 0.001 (Significativo)', 
          fontsize=14, fontweight='bold')
plt.xlabel('Proximidade ao Rio Charles\n(0 = Longe, 1 = Próximo)')
plt.ylabel('Preço dos Imóveis (MEDV em $1000s)')

# Adicionar estatísticas
grupo_longe = df[df['CHAS'] == 0]['MEDV']
grupo_rio = df[df['CHAS'] == 1]['MEDV']

plt.text(1.3, 35, f'Longe do Rio:\nMédia: ${grupo_longe.mean():.2f}k\nn = {len(grupo_longe)}', 
         bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue"))
plt.text(1.3, 45, f'Próximo ao Rio:\nMédia: ${grupo_rio.mean():.2f}k\nn = {len(grupo_rio)}', 
         bbox=dict(boxstyle="round,pad=0.5", facecolor="orange"))

diferenca = grupo_rio.mean() - grupo_longe.mean()
percentual = (diferenca / grupo_longe.mean()) * 100
plt.text(1.3, 25, f'Diferença: +${diferenca:.2f}k\n(+{percentual:.1f}%)', 
         bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow", alpha=0.8))

plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('slide7_hipotese_rio.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🚨 **SLIDE 8: HIPÓTESE CRIMINALIDADE**
**Gráficos necessários:** BOXPLOT POR QUARTIS

### **Gráfico principal:**
```python
# Criar quartis de criminalidade
df['CRIM_quartil'] = pd.qcut(df['CRIM'], q=4, labels=['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta'])

plt.figure(figsize=(12, 8))

# Boxplot por quartis
df.boxplot(column='MEDV', by='CRIM_quartil', ax=plt.gca())

plt.suptitle('')  # Remove título automático
plt.title('Hipótese: Criminalidade vs Preços dos Imóveis\nTeste t (Baixa vs Alta): p < 0.001', 
          fontsize=14, fontweight='bold')
plt.xlabel('Nível de Criminalidade (Quartis)')
plt.ylabel('Preço dos Imóveis (MEDV em $1000s)')

# Adicionar médias por quartil
for i, quartil in enumerate(['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta']):
    media = df[df['CRIM_quartil'] == quartil]['MEDV'].mean()
    plt.text(i+1, media + 2, f'${media:.1f}k', ha='center', 
             bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.8))

# Destacar diferença extremos
baixa_media = df[df['CRIM_quartil'] == 'Baixa']['MEDV'].mean()
alta_media = df[df['CRIM_quartil'] == 'Alta']['MEDV'].mean()
diferenca = baixa_media - alta_media
percentual = (diferenca / alta_media) * 100

plt.text(2.5, 45, f'Diferença Extremos:\n${diferenca:.1f}k ({percentual:.0f}%)', 
         ha='center', fontsize=12, fontweight='bold',
         bbox=dict(boxstyle="round,pad=0.5", facecolor="red", alpha=0.8))

plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('slide8_hipotese_crime.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 💡 **SLIDE 9: CONCLUSÕES**
**Gráficos necessários:** GRÁFICO RESUMO

### **Gráfico principal:**
```python
# Gráfico resumo dos principais fatores
fatores = ['Status\n(LSTAT)', 'Quartos\n(RM)', 'Educação\n(PTRATIO)', 
           'Industrial\n(INDUS)', 'Impostos\n(TAX)', 'Poluição\n(NOX)']
correlacoes = [-0.736, 0.695, -0.508, -0.482, -0.469, -0.427]
cores = ['red' if x < 0 else 'green' for x in correlacoes]

plt.figure(figsize=(14, 8))

# Gráfico de barras
bars = plt.bar(fatores, correlacoes, color=cores, alpha=0.7, edgecolor='black')

plt.title('Fatores Determinantes dos Preços dos Imóveis\nTop 6 Correlações com MEDV', 
          fontsize=16, fontweight='bold')
plt.ylabel('Correlação com Preços (MEDV)')
plt.xlabel('Fatores')

# Adicionar valores nas barras
for bar, valor in zip(bars, correlacoes):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + (0.02 if height > 0 else -0.04),
             f'{valor:.3f}', ha='center', va='bottom' if height > 0 else 'top', 
             fontweight='bold', fontsize=11)

# Linhas de referência
plt.axhline(y=0, color='black', linestyle='-', alpha=0.3)
plt.axhline(y=0.5, color='orange', linestyle='--', alpha=0.5, label='Moderada (0.5)')
plt.axhline(y=-0.5, color='orange', linestyle='--', alpha=0.5)
plt.axhline(y=0.7, color='red', linestyle='--', alpha=0.5, label='Forte (0.7)')
plt.axhline(y=-0.7, color='red', linestyle='--', alpha=0.5)

plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('slide9_conclusoes.png', dpi=300, bbox_inches='tight')
plt.show()
```

---

## 🎤 **SLIDE 10: CONSIDERAÇÕES FINAIS**
**Gráficos necessários:** NENHUM
- Slide apenas textual com validação

---

## 📋 **RESUMO DE CAPTURAS NECESSÁRIAS:**

1. **slide2_distribuicoes.png** - Histogramas principais variáveis
2. **slide3_quartis.png** - Boxplots com quartis anotados  
3. **slide4_categoricas.png** - Distribuição CHAS
4. **slide5_correlacoes_gerais.png** - Heatmap matriz correlação
5. **slide6_correlacoes_medv.png** - Barras Top 6 com MEDV
6. **slide7_hipotese_rio.png** - Boxplot Rio Charles
7. **slide8_hipotese_crime.png** - Boxplot criminalidade
8. **slide9_conclusoes.png** - Resumo fatores determinantes

## 💡 **INSTRUÇÕES DE USO:**

1. **Copie cada código** na ordem dos slides
2. **Execute** e **capture screenshot** de cada gráfico
3. **Salve** com os nomes sugeridos
4. **Insira** nos slides correspondentes
5. **Ajuste tamanho** conforme necessário

**Total: 8 gráficos para uma apresentação completa e profissional!**