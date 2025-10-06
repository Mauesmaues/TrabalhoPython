import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import pearsonr, spearmanr
import numpy as np

# --- Configuração ---
CORRELATION_METHOD = 'pearson' # Altere para 'spearman' se desejar o método não-paramétrico
SIGNIFICANCE_LEVEL = 0.05      # Nível de significância (alfa)
TARGET_VARIABLE = 'MEDV'       # Variável alvo (preços dos imóveis)

# --- 1. Carregamento e Preparação dos Dados ---
try:
    # Carregamento do dataset Boston Housing
    df = pd.read_csv('HousingData.csv')
    print(f"Dataset carregado com sucesso! Dimensões: {df.shape}")
except FileNotFoundError:
    print("Erro: O arquivo 'HousingData.csv' não foi encontrado. Verifique o caminho.")
    exit()

# Verificar se a variável alvo existe
if TARGET_VARIABLE not in df.columns:
    print(f"Erro: A variável '{TARGET_VARIABLE}' não foi encontrada no dataset.")
    print(f"Colunas disponíveis: {list(df.columns)}")
    exit()

# Selecionar apenas colunas numéricas
df_numerico = df.select_dtypes(include=['number'])
print(f"Colunas numéricas encontradas: {list(df_numerico.columns)}")

# Remover a própria variável MEDV da lista de correlações (evitar autocorrelação)
colunas_preditoras = [col for col in df_numerico.columns if col != TARGET_VARIABLE]
print(f"Variáveis preditoras para correlação com {TARGET_VARIABLE}: {len(colunas_preditoras)}")

# --- 2. Análise Detalhada de Correlações com MEDV ---

print(f"\n{'='*80}")
print(f"ANÁLISE DE CORRELAÇÃO - TODAS AS VARIÁVEIS vs {TARGET_VARIABLE}")
print(f"{'='*80}")
print(f"Método: {CORRELATION_METHOD.capitalize()}")
print(f"Nível de significância: {SIGNIFICANCE_LEVEL}")
print(f"{'='*80}")

resultados = []

# Analisar correlação de cada variável com MEDV
for variavel in colunas_preditoras:
    
    # Remover valores ausentes para o par de variáveis
    dados_limpos = df_numerico[[variavel, TARGET_VARIABLE]].dropna()
    
    if len(dados_limpos) < 3:  # Precisa de pelo menos 3 observações
        print(f"Aviso: {variavel} tem poucos dados válidos. Pulando...")
        continue
    
    # 2.1. Cálculo do Valor (r) e Confirmação (p-valor)
    if CORRELATION_METHOD == 'spearman':
        valor_r, p_valor = spearmanr(dados_limpos[variavel], dados_limpos[TARGET_VARIABLE])
    else: # Pearson
        valor_r, p_valor = pearsonr(dados_limpos[variavel], dados_limpos[TARGET_VARIABLE])

    # 2.2. Determinação da Direção
    if valor_r > 0:
        direcao = 'Positiva'
        interpretacao_direcao = f'↗️ Quando {variavel} aumenta, {TARGET_VARIABLE} tende a aumentar'
    elif valor_r < 0:
        direcao = 'Negativa'
        interpretacao_direcao = f'↘️ Quando {variavel} aumenta, {TARGET_VARIABLE} tende a diminuir'
    else:
        direcao = 'Neutra'
        interpretacao_direcao = f'➡️ Não há relação linear clara'

    # 2.3. Determinação da Força (Regra de Cohen)
    abs_r = abs(valor_r)
    if abs_r >= 0.7:
        forca = 'Forte'
        cor_forca = '🔴'
    elif abs_r >= 0.5:
        forca = 'Moderada'
        cor_forca = '🟡'
    elif abs_r >= 0.3:
        forca = 'Fraca'
        cor_forca = '🟢'
    else:
        forca = 'Muito Fraca/Nula'
        cor_forca = '⚪'
        
    # 2.4. Determinação da Confirmação (Teste de Hipótese)
    significativa = p_valor < SIGNIFICANCE_LEVEL
    confirmacao = 'Significativa ✅' if significativa else 'Não Significativa ❌'
    
    # 2.5. Interpretação prática para imóveis
    if significativa and abs_r >= 0.3:
        if variavel == 'CRIM':
            interpretacao = "🚨 Maior criminalidade → Preços menores"
        elif variavel == 'RM':
            interpretacao = "🏠 Mais quartos → Preços maiores"
        elif variavel == 'LSTAT':
            interpretacao = "💰 Menor status socioeconômico → Preços menores"
        elif variavel == 'PTRATIO':
            interpretacao = "🎓 Maior razão aluno/professor → Preços menores"
        elif variavel == 'NOX':
            interpretacao = "🏭 Mais poluição → Preços menores"
        elif variavel == 'DIS':
            interpretacao = "🏢 Maior distância centros emprego → Preços menores"
        elif variavel == 'AGE':
            interpretacao = "🏚️ Imóveis mais antigos → Preços menores"
        elif variavel == 'TAX':
            interpretacao = "💸 Maiores impostos → Preços menores"
        else:
            interpretacao = f"Relação {forca.lower()} {direcao.lower()} com preços"
    else:
        interpretacao = "Relação não significativa ou muito fraca"

    # Adicionar resultado
    resultados.append({
        'Variável': variavel,
        'Correlação (r)': round(valor_r, 4),
        'Direção': direcao,
        'Força': forca,
        'P-valor': f"{p_valor:.2e}",
        'Significativa': confirmacao,
        'Interpretação': interpretacao,
        'Abs_r': abs_r  # Para ordenação
    })
    
    # Exibir resultado detalhado
    print(f"\n{cor_forca} {variavel} vs {TARGET_VARIABLE}")
    print(f"   Correlação: {valor_r:.4f} ({forca} {direcao})")
    print(f"   P-valor: {p_valor:.2e} ({confirmacao})")
    print(f"   💡 {interpretacao}")

# --- 3. Criação do DataFrame de Resultados ---
df_resultados = pd.DataFrame(resultados)

# Ordenar por força da correlação (valor absoluto)
df_resultados = df_resultados.sort_values('Abs_r', ascending=False)

# Remover coluna auxiliar
df_display = df_resultados.drop('Abs_r', axis=1)

print(f"\n{'='*80}")
print("RESUMO ORDENADO POR FORÇA DA CORRELAÇÃO")
print(f"{'='*80}")
print(df_display.to_string(index=False))

# --- 4. Análise das Correlações Mais Importantes ---
print(f"\n{'='*80}")
print("TOP 5 CORRELAÇÕES MAIS FORTES COM PREÇOS")
print(f"{'='*80}")

top_5 = df_resultados.head(5)
for idx, row in top_5.iterrows():
    print(f"{idx+1}. {row['Variável']}: r = {row['Correlação (r)']} ({row['Força']} {row['Direção']})")
    print(f"   {row['Interpretação']}")

# --- 5. Visualizações ---

# 5.1. Gráfico de Barras das Correlações
plt.figure(figsize=(14, 8))
correlacoes = df_resultados['Correlação (r)'].values
variaveis = df_resultados['Variável'].values
cores = ['red' if x < 0 else 'blue' for x in correlacoes]

plt.barh(variaveis, correlacoes, color=cores, alpha=0.7)
plt.xlabel(f'Correlação com {TARGET_VARIABLE}')
plt.ylabel('Variáveis')
plt.title(f'Correlações de Todas as Variáveis com {TARGET_VARIABLE}\n(Método: {CORRELATION_METHOD.capitalize()})')
plt.axvline(x=0, color='black', linestyle='-', alpha=0.3)
plt.axvline(x=0.3, color='green', linestyle='--', alpha=0.5, label='Fraca (0.3)')
plt.axvline(x=-0.3, color='green', linestyle='--', alpha=0.5)
plt.axvline(x=0.5, color='orange', linestyle='--', alpha=0.5, label='Moderada (0.5)')
plt.axvline(x=-0.5, color='orange', linestyle='--', alpha=0.5)
plt.axvline(x=0.7, color='red', linestyle='--', alpha=0.5, label='Forte (0.7)')
plt.axvline(x=-0.7, color='red', linestyle='--', alpha=0.5)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'correlacoes_{TARGET_VARIABLE.lower()}.png', dpi=300, bbox_inches='tight')
plt.show()

# 5.2. Scatter plots das correlações mais fortes
correlacoes_fortes = df_resultados[df_resultados['Abs_r'] >= 0.5].head(6)

if len(correlacoes_fortes) > 0:
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()
    
    for i, (_, row) in enumerate(correlacoes_fortes.iterrows()):
        if i >= 6:  # Máximo 6 gráficos
            break
            
        var = row['Variável']
        ax = axes[i]
        
        # Limpar dados para garantir mesmo tamanho
        dados_plot = df[[var, TARGET_VARIABLE]].dropna()
        
        # Scatter plot
        ax.scatter(dados_plot[var], dados_plot[TARGET_VARIABLE], alpha=0.6, color='darkblue')
        
        # Linha de tendência
        if len(dados_plot) > 1:  # Precisa de pelo menos 2 pontos
            z = np.polyfit(dados_plot[var], dados_plot[TARGET_VARIABLE], 1)
            p = np.poly1d(z)
            ax.plot(dados_plot[var], p(dados_plot[var]), "r--", alpha=0.8)
        
        ax.set_xlabel(var)
        ax.set_ylabel(TARGET_VARIABLE)
        ax.set_title(f'{var} vs {TARGET_VARIABLE}\nr = {row["Correlação (r)"]} ({row["Força"]})')
        ax.grid(True, alpha=0.3)
    
    # Remover subplots vazios
    for j in range(len(correlacoes_fortes), 6):
        fig.delaxes(axes[j])
    
    plt.suptitle(f'Scatter Plots - Correlações Mais Fortes com {TARGET_VARIABLE}', fontsize=16)
    plt.tight_layout()
    plt.savefig(f'scatter_plots_{TARGET_VARIABLE.lower()}.png', dpi=300, bbox_inches='tight')
    plt.show()

# 5.3. Heatmap específico para MEDV
correlacoes_medv = df[colunas_preditoras + [TARGET_VARIABLE]].corr()[[TARGET_VARIABLE]].sort_values(TARGET_VARIABLE, key=abs, ascending=False)

plt.figure(figsize=(8, 12))
sns.heatmap(correlacoes_medv, annot=True, cmap='RdBu_r', center=0, 
            fmt='.3f', cbar_kws={'label': f'Correlação com {TARGET_VARIABLE}'})
plt.title(f'Correlações com {TARGET_VARIABLE} - Ordenadas por Força')
plt.tight_layout()
plt.savefig(f'heatmap_{TARGET_VARIABLE.lower()}.png', dpi=300, bbox_inches='tight')
plt.show()

print(f"\n{'='*80}")
print("ANÁLISE CONCLUÍDA!")
print(f"{'='*80}")
print("Arquivos gerados:")
print(f"• correlacoes_{TARGET_VARIABLE.lower()}.png - Gráfico de barras")
print(f"• scatter_plots_{TARGET_VARIABLE.lower()}.png - Gráficos de dispersão")
print(f"• heatmap_{TARGET_VARIABLE.lower()}.png - Mapa de calor")
print(f"{'='*80}")
