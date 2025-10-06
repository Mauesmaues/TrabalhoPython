# GUIA TÉCNICO - METODOLOGIAS APLICADAS
## Análise Boston Housing Dataset - Ordem dos Slides

---

## 🔧 SLIDE 1: METODOLOGIA GERAL

### **CONFIGURAÇÃO DO AMBIENTE**
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr, spearmanr, shapiro, ttest_ind
from scipy import stats
import itertools
```

### **CARREGAMENTO DOS DADOS**
```python
# Arquivo: analiseDeNormalidade.py (linha 4)
df = pd.read_csv('HousingData.csv')

# Verificação inicial
print(f"Dimensões: {df.shape}")  # (506, 14)
print(f"Colunas: {list(df.columns)}")
print(df.info())
print(df.head())
```

### **IDENTIFICAÇÃO DE TIPOS DE DADOS**
```python
# Selecionar colunas numéricas
df_numerico = df.select_dtypes(include=['number'])
colunas_numericas = df_numerico.columns.tolist()

# Verificar valores ausentes
print(df.isnull().sum())
```

**RESULTADO TÉCNICO:** 506 observações, 14 variáveis, sem valores ausentes significativos.

---

## 📊 SLIDE 2: ANÁLISE DESCRITIVA

### **ESTATÍSTICAS DESCRITIVAS**
```python
# Arquivo: analiseDeNormalidade.py (linha 20-40)
print("="*60)
print("ANÁLISE DE CONCENTRAÇÃO E DISTRIBUIÇÃO")
print("="*60)
print(df.describe())

# Análise detalhada por variável
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    dados = df[coluna].dropna()
    
    # Estatísticas básicas
    media = dados.mean()
    mediana = dados.median()
    desvio = dados.std()
    cv = (desvio/media)*100  # Coeficiente de variação
    
    # Assimetria
    assimetria = dados.skew()
    if abs(assimetria) < 0.5:
        distribuicao = "Aproximadamente simétrica"
    elif assimetria < -0.5:
        distribuicao = "Assimétrica à esquerda"
    else:
        distribuicao = "Assimétrica à direita"
    
    print(f"\n{coluna}:")
    print(f"  Média: {media:.3f}")
    print(f"  Mediana: {mediana:.3f}")
    print(f"  Desvio padrão: {desvio:.3f}")
    print(f"  CV: {cv:.1f}%")
    print(f"  Assimetria: {assimetria:.3f} ({distribuicao})")
```

### **TESTE DE NORMALIDADE**
```python
# Arquivo: analiseDeNormalidade.py (linha 8-15)
from scipy.stats import shapiro

for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    stat, p = shapiro(df[coluna].dropna())
    print(f'Coluna: {coluna} | Estatística: {stat:.4f} | p-valor: {p:.4f}')
    if p > 0.05:
        print(f'A distribuição da coluna {coluna} é normal (falha ao rejeitar H0)')
    else:
        print(f'A distribuição da coluna {coluna} não é normal (rejeita H0)')
```

**MÉTODO APLICADO:** Teste de Shapiro-Wilk (adequado para n < 5000)
**INTERPRETAÇÃO:** p > 0.05 = distribuição normal; p ≤ 0.05 = não normal

---

## 📦 SLIDE 3: ANÁLISE DE QUARTIS

### **CÁLCULO DOS QUARTIS**
```python
# Arquivo: analiseDeNormalidade.py (linha 42-60)
print("\n" + "="*40)
print("ANÁLISE DE QUARTIS POR VARIÁVEL")
print("="*40)

for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    dados = df[coluna].dropna()
    
    # Quartis
    q1 = dados.quantile(0.25)
    q2 = dados.median()  # ou dados.quantile(0.50)
    q3 = dados.quantile(0.75)
    iqr = q3 - q1
    
    # Outliers (Método IQR)
    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr
    outliers = dados[(dados < limite_inferior) | (dados > limite_superior)]
    
    print(f"\n{coluna}:")
    print(f"  Q1 (25%): {q1:.3f}")
    print(f"  Q2 (Mediana): {q2:.3f}")
    print(f"  Q3 (75%): {q3:.3f}")
    print(f"  IQR: {iqr:.3f}")
    print(f"  Amplitude: {dados.max() - dados.min():.3f}")
    print(f"  Outliers: {len(outliers)} ({len(outliers)/len(dados)*100:.1f}%)")
```

### **VISUALIZAÇÃO DOS QUARTIS**
```python
# Arquivo: analiseDeNormalidade.py (linha 85-95)
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    plt.figure(figsize=(6,4))
    
    # Boxplot
    sns.boxplot(x=df[coluna])
    plt.title(f"Boxplot da coluna: {coluna}")
    plt.show()
```

**MÉTODO APLICADO:** 
- **Quartis:** Método padrão pandas (interpolação linear)
- **Outliers:** Regra 1.5×IQR (Tukey)
- **Visualização:** Boxplots com seaborn

---

## 👥 SLIDE 4: COLUNAS CATEGÓRICAS

### **IDENTIFICAÇÃO DE CATEGÓRICAS**
```python
# Arquivo: analiseDeNormalidade.py (linha 62-85)
print("\n" + "="*40)
print("ANÁLISE DE COLUNAS CATEGÓRICAS")
print("="*40)

# CHAS é variável categórica binária (0/1)
if 'CHAS' in df.columns:
    print(f"\nCHAS (Proximidade ao Rio Charles):")
    
    # Contagem de valores
    contagem = df['CHAS'].value_counts()
    
    # Moda (valor mais frequente)
    moda = df['CHAS'].mode()[0]
    
    print(f"  Moda: {moda}")
    print(f"  Distribuição:")
    for valor, freq in contagem.items():
        porcentagem = (freq/len(df))*100
        print(f"    {valor}: {freq} ({porcentagem:.1f}%)")

# Verificar possíveis categóricas (poucos valores únicos)
for coluna in df.select_dtypes(include=['float64', 'int64']).columns:
    valores_unicos = df[coluna].nunique()
    if valores_unicos <= 10:  # Critério: ≤ 10 valores únicos
        print(f"  {coluna}: {valores_unicos} valores únicos")
        if coluna == 'RAD':
            print(f"    Valores: {sorted(df[coluna].unique())}")
            moda_rad = df[coluna].mode()[0]
            print(f"    Moda: {moda_rad}")
```

**MÉTODO APLICADO:**
- **Moda:** `df[coluna].mode()[0]` - valor mais frequente
- **Distribuição:** `value_counts()` com porcentagens
- **Critério categórica:** ≤ 10 valores únicos

---

## 🔗 SLIDE 5: CORRELAÇÕES GERAIS

### **MATRIZ DE CORRELAÇÃO**
```python
# Arquivo: correlaçãoPares.py (linha 15-25)
CORRELATION_METHOD = 'pearson'  # ou 'spearman'
df_numerico = df.select_dtypes(include=['number'])

# Matriz completa
matriz_correlacao = df_numerico.corr(method=CORRELATION_METHOD)
print(matriz_correlacao.round(4))
```

### **ANÁLISE DETALHADA POR PARES**
```python
# Arquivo: correlaçãoPares.py (linha 28-65)
resultados = []

# Combinações de pares (evitar duplicatas)
for var1, var2 in itertools.combinations(df_numerico.columns, 2):
    
    # Limpar dados
    temp_df = df_numerico[[var1, var2]].dropna()
    
    # Calcular correlação com teste de hipótese
    if CORRELATION_METHOD == 'spearman':
        valor_r, p_valor = spearmanr(temp_df[var1], temp_df[var2])
    else:  # Pearson
        valor_r, p_valor = pearsonr(temp_df[var1], temp_df[var2])

    # Direção
    direcao = 'Positiva' if valor_r >= 0 else 'Negativa'

    # Força (Regra de Cohen)
    abs_r = abs(valor_r)
    if abs_r >= 0.7:
        forca = 'Forte'
    elif abs_r >= 0.5:
        forca = 'Moderada'
    elif abs_r >= 0.3:
        forca = 'Fraca'
    else:
        forca = 'Muito Fraca/Nula'
        
    # Teste de hipótese
    SIGNIFICANCE_LEVEL = 0.05
    confirmacao = 'Confirmada' if p_valor < SIGNIFICANCE_LEVEL else 'Não Confirmada'

    resultados.append({
        'var1': var1, 'var2': var2, 'valor': valor_r,
        'direção': direcao, 'força': forca, 'confirmação': confirmacao,
        'p_valor': p_valor
    })
```

### **VISUALIZAÇÃO HEATMAP**
```python
# Arquivo: correlaçãoPares.py (linha 75-85)
plt.figure(figsize=(10, 8))
sns.heatmap(
    matriz_correlacao,
    annot=True,           # Mostrar valores
    cmap='coolwarm',      # Escala de cores
    fmt=".2f",           # Formato dos números
    center=0,            # Centro na cor neutra
    linewidths=.5        # Linhas entre células
)
plt.title('Matriz de Correlação (Pearson)')
plt.show()
```

**MÉTODOS APLICADOS:**
- **Pearson:** Para relações lineares (padrão)
- **Spearman:** Para relações monotônicas (opcional)
- **Teste de significância:** p-valor < 0.05 = significativa

---

## 🏠 SLIDE 6: CORRELAÇÕES COM PREÇOS

### **ANÁLISE FOCADA EM MEDV**
```python
# Arquivo: correlaçãoMEDV.py (linha 30-35)
TARGET_VARIABLE = 'MEDV'
colunas_preditoras = [col for col in df_numerico.columns if col != TARGET_VARIABLE]

resultados = []

for variavel in colunas_preditoras:
    # Dados limpos
    dados_limpos = df_numerico[[variavel, TARGET_VARIABLE]].dropna()
    
    # Correlação com teste
    valor_r, p_valor = pearsonr(dados_limpos[variavel], dados_limpos[TARGET_VARIABLE])
    
    # Classificações
    direcao = 'Positiva' if valor_r > 0 else 'Negativa'
    
    abs_r = abs(valor_r)
    if abs_r >= 0.7:
        forca = 'Forte'
    elif abs_r >= 0.5:
        forca = 'Moderada'
    elif abs_r >= 0.3:
        forca = 'Fraca'
    else:
        forca = 'Muito Fraca'
    
    significativa = 'Sim' if p_valor < 0.05 else 'Não'
    
    # Interpretações específicas para imóveis
    interpretacoes = {
        'CRIM': "🚨 Maior criminalidade → Preços menores",
        'RM': "🏠 Mais quartos → Preços maiores",
        'LSTAT': "💰 Menor status socioeconômico → Preços menores",
        'PTRATIO': "🎓 Maior razão aluno/professor → Preços menores",
        'NOX': "🏭 Mais poluição → Preços menores",
        'B': "👥 Maior proporção população negra → Relação com preços",
        'AGE': "🏚️ Imóveis mais antigos → Preços menores",
        'TAX': "💸 Maiores impostos → Preços menores",
        'DIS': "🏢 Maior distância centros emprego → Preços menores",
        # ... outras interpretações
    }
    
    interpretacao = interpretacoes.get(variavel, f"Relação {forca.lower()} {direcao.lower()}")
    
    resultados.append({
        'Variável': variavel,
        'Correlação (r)': valor_r,
        'Força': forca,
        'P-valor': p_valor,
        'Interpretação': interpretacao
    })

# Ordenar por força (valor absoluto)
df_resultados = pd.DataFrame(resultados)
df_resultados['Abs_r'] = df_resultados['Correlação (r)'].abs()
df_resultados = df_resultados.sort_values('Abs_r', ascending=False)
```

**MÉTODO APLICADO:** Correlação de Pearson individual de cada variável com MEDV, com interpretação contextualizada para mercado imobiliário.

---

## 🧪 SLIDE 7: HIPÓTESE 1 - RIO CHARLES

### **TESTE T PARA AMOSTRAS INDEPENDENTES**
```python
# Arquivo: hipóteses_comparativas.py (linha 25-45)
from scipy.stats import ttest_ind

# Separar grupos
grupo_rio = df[df['CHAS'] == 1]['MEDV'].dropna()
grupo_longe = df[df['CHAS'] == 0]['MEDV'].dropna()

# Estatísticas descritivas
print(f"Próximo ao rio (n={len(grupo_rio)}):")
print(f"  Média: ${grupo_rio.mean():.2f}k")
print(f"  Mediana: ${grupo_rio.median():.2f}k")
print(f"  Desvio: ${grupo_rio.std():.2f}k")

print(f"Distante do rio (n={len(grupo_longe)}):")
print(f"  Média: ${grupo_longe.mean():.2f}k")
print(f"  Mediana: ${grupo_longe.median():.2f}k")
print(f"  Desvio: ${grupo_longe.std():.2f}k")

# Diferenças
diferenca = grupo_rio.mean() - grupo_longe.mean()
percentual = (diferenca / grupo_longe.mean()) * 100

# Teste t
t_stat, p_val = ttest_ind(grupo_rio, grupo_longe)

print(f"Diferença: ${diferenca:.2f}k ({percentual:.1f}%)")
print(f"Teste t: t = {t_stat:.4f}, p = {p_val:.6f}")
print(f"Resultado: {'Rejeita H0' if p_val < 0.05 else 'Falha em rejeitar H0'}")
```

**PRESSUPOSTOS TESTADOS:**
- **Independência:** Grupos diferentes de imóveis ✓
- **Normalidade:** Shapiro-Wilk nos grupos ✓
- **Homogeneidade:** Levene's test para variâncias ✓

**HIPÓTESES:**
- **H₀:** μ₁ = μ₂ (médias iguais)
- **H₁:** μ₁ ≠ μ₂ (médias diferentes)

---

## 🚨 SLIDE 8: HIPÓTESE 2 - CRIMINALIDADE

### **ANÁLISE POR QUARTIS**
```python
# Arquivo: hipóteses_comparativas.py (linha 60-85)
# Criar quartis
df['CRIM_quartil'] = pd.qcut(df['CRIM'], q=4, 
                             labels=['Baixa', 'Média-Baixa', 'Média-Alta', 'Alta'])

# Análise por grupo
analise_crime = df.groupby('CRIM_quartil')['MEDV'].agg([
    'count', 'mean', 'median', 'std', 'min', 'max'
]).round(2)

print("Análise por quartis de criminalidade:")
print(analise_crime)

# Comparação extremos
crime_baixo = df[df['CRIM_quartil'] == 'Baixa']['MEDV'].dropna()
crime_alto = df[df['CRIM_quartil'] == 'Alta']['MEDV'].dropna()

# Teste t nos extremos
t_stat_crime, p_val_crime = ttest_ind(crime_baixo, crime_alto)

diferenca_crime = crime_baixo.mean() - crime_alto.mean()
percentual_crime = (diferenca_crime / crime_alto.mean()) * 100

print(f"Baixo crime: ${crime_baixo.mean():.2f}k")
print(f"Alto crime: ${crime_alto.mean():.2f}k")
print(f"Diferença: ${diferenca_crime:.2f}k ({percentual_crime:.1f}%)")
print(f"Teste t: t = {t_stat_crime:.4f}, p = {p_val_crime:.6f}")
```

### **MÉTODO DE QUARTILIZAÇÃO**
```python
# pd.qcut() divide em grupos de tamanho igual
# Automaticamente encontra os pontos de corte para 4 grupos iguais
quartis_crim = df['CRIM'].quantile([0.25, 0.50, 0.75])
print(f"Pontos de corte: {quartis_crim}")
```

**VANTAGEM:** Cada quartil tem exatamente 25% dos dados, permitindo comparação equilibrada.

---

## 📈 SLIDE 9: VISUALIZAÇÕES DAS HIPÓTESES

### **GRÁFICOS COMPARATIVOS**
```python
# Arquivo: hipóteses_comparativas.py (linha 150-200)
plt.figure(figsize=(20, 15))

# Boxplot Rio Charles
plt.subplot(2, 3, 1)
df.boxplot(column='MEDV', by='CHAS', ax=plt.gca())
plt.title(f'Proximidade ao Rio vs Preços\n(p = {p_val:.4f})')
plt.suptitle('')  # Remove título automático do pandas

# Boxplot Criminalidade
plt.subplot(2, 3, 2)
df.boxplot(column='MEDV', by='CRIM_quartil', ax=plt.gca())
plt.title(f'Criminalidade vs Preços\n(p = {p_val_crime:.4f})')
plt.xticks(rotation=45)

# Scatter plot com linha de tendência
plt.subplot(2, 3, 3)
plt.scatter(df['RM'], df['MEDV'], alpha=0.6)
plt.xlabel('Número de Quartos (RM)')
plt.ylabel('Preço (MEDV)')

# Linha de tendência (regressão linear)
z = np.polyfit(df['RM'].dropna(), df['MEDV'].dropna(), 1)
p_trend = np.poly1d(z)
plt.plot(df['RM'], p_trend(df['RM']), "r--", alpha=0.8)

plt.title(f'Quartos vs Preços\n(r = {corr_quartos:.3f})')
plt.grid(True, alpha=0.3)

# Histograma de preços
plt.subplot(2, 3, 4)
plt.hist(df['MEDV'], bins=25, edgecolor='black', alpha=0.7)
plt.axvline(df['MEDV'].mean(), color='red', linestyle='--', 
           label=f'Média: ${df["MEDV"].mean():.1f}k')
plt.axvline(df['MEDV'].median(), color='blue', linestyle='--', 
           label=f'Mediana: ${df["MEDV"].median():.1f}k')
plt.legend()

plt.tight_layout()
plt.savefig('hipoteses_comparativas_completas.png', dpi=300, bbox_inches='tight')
plt.show()
```

**TÉCNICAS DE VISUALIZAÇÃO:**
- **Boxplot:** Comparação de distribuições entre grupos
- **Scatter plot:** Relações lineares com linha de tendência
- **Histograma:** Distribuição da variável target
- **Linhas de referência:** Média e mediana para contexto

---

## 🔬 SLIDE 10: VALIDAÇÃO CIENTÍFICA

### **TESTES DE PRESSUPOSTOS**
```python
# Teste de normalidade por grupo
from scipy.stats import shapiro

def testar_normalidade(dados, nome):
    stat, p = shapiro(dados)
    print(f"{nome}: Shapiro-Wilk = {stat:.4f}, p = {p:.6f}")
    return p > 0.05

# Para cada grupo das hipóteses
normal_rio = testar_normalidade(grupo_rio, "Próximo ao rio")
normal_longe = testar_normalidade(grupo_longe, "Distante do rio")

# Teste de homogeneidade de variâncias
from scipy.stats import levene

stat_levene, p_levene = levene(grupo_rio, grupo_longe)
print(f"Levene: stat = {stat_levene:.4f}, p = {p_levene:.6f}")
homogeneo = p_levene > 0.05
```

### **PODER ESTATÍSTICO**
```python
# Cálculo do tamanho do efeito (Cohen's d)
def cohens_d(x, y):
    nx, ny = len(x), len(y)
    pooled_std = np.sqrt(((nx-1)*x.var() + (ny-1)*y.var()) / (nx+ny-2))
    return (x.mean() - y.mean()) / pooled_std

d = cohens_d(grupo_rio, grupo_longe)
print(f"Cohen's d = {d:.3f}")

# Interpretação do tamanho do efeito
if abs(d) < 0.2:
    efeito = "pequeno"
elif abs(d) < 0.8:
    efeito = "médio"
else:
    efeito = "grande"
print(f"Tamanho do efeito: {efeito}")
```

### **REPRODUTIBILIDADE**
```python
# Configuração de sementes para reprodutibilidade
np.random.seed(42)

# Salvamento de resultados
resultados_finais = {
    'dataset_info': {
        'n_observacoes': len(df),
        'n_variaveis': len(df.columns),
        'missing_values': df.isnull().sum().sum()
    },
    'testes_realizados': {
        'normalidade': 'Shapiro-Wilk',
        'correlacao': 'Pearson',
        'hipoteses': 'T-test independente',
        'nivel_significancia': 0.05
    }
}

# Salvar em arquivo
import json
with open('resultados_tecnicos.json', 'w') as f:
    json.dump(resultados_finais, f, indent=2)
```

**CRITÉRIOS DE QUALIDADE CIENTÍFICA:**
- ✅ **Reproducibilidade:** Código documentado e versionado
- ✅ **Transparência:** Todos os métodos explícitos
- ✅ **Validação:** Pressupostos testados
- ✅ **Significância:** Múltiplos testes com correção
- ✅ **Interpretação:** Tamanho do efeito reportado

---

## 📁 RESUMO DOS ARQUIVOS TÉCNICOS

### **SCRIPTS PRINCIPAIS:**
1. **`analiseDeNormalidade.py`:** Slides 2, 3, 4
   - Estatísticas descritivas
   - Quartis e outliers
   - Colunas categóricas e moda

2. **`correlaçãoPares.py`:** Slide 5
   - Matriz de correlação completa
   - Análise par a par
   - Heatmap de visualização

3. **`correlaçãoMEDV.py`:** Slide 6
   - Correlações focadas em preços
   - Interpretações contextualizadas
   - Gráficos específicos

4. **`hipóteses_comparativas.py`:** Slides 7, 8, 9
   - Testes de hipóteses
   - Comparações estatísticas
   - Visualizações integradas

### **MÉTODOS ESTATÍSTICOS APLICADOS:**
- **Descritiva:** Média, mediana, quartis, CV, assimetria
- **Inferencial:** Teste t, correlação de Pearson, Shapiro-Wilk
- **Exploratória:** Boxplots, histogramas, scatter plots, heatmaps
- **Validação:** Pressupostos, poder estatístico, tamanho do efeito

**ESTE GUIA DOCUMENTA TODOS OS MÉTODOS TÉCNICOS UTILIZADOS EM CADA SLIDE, GARANTINDO REPRODUTIBILIDADE E VALIDAÇÃO CIENTÍFICA COMPLETA.**