# ==============================================================================
# 3. ANÁLISE DE MODA - APENAS CHAS
# ==============================================================================

def analisar_moda(df, categoricas):
    """Analisa a moda das variáveis categóricas"""
    print("\n" + "="*60)
    print("ANÁLISE DE MODA - VARIÁVEIS CATEGÓRICAS")
    print("="*60)
    
    if not categoricas:
        print("⚠️  Nenhuma variável categórica encontrada para análise de moda.")
        return
    
    # Analisar apenas CHAS (única variável categórica)
    if 'CHAS' in categoricas:
        print(f"\n🌊 ANÁLISE DE MODA: CHAS (Proximidade ao Rio Charles)")
        print("-" * 50)
        
        # Calcular frequências
        frequencias = df['CHAS'].value_counts().sort_index()
        total = len(df)
        
        print(f"📊 Distribuição de frequências:")
        for valor in frequencias.index:
            freq = frequencias[valor]
            percentual = (freq / total) * 100
            categoria = "Longe do Rio Charles" if valor == 0 else "Próximo ao Rio Charles"
            print(f"   CHAS = {valor} ({categoria}): {freq} bairros ({percentual:.1f}%)")
        
        # Identificar a moda
        moda = df['CHAS'].mode()[0]
        freq_moda = frequencias[moda]
        perc_moda = (freq_moda / total) * 100
        categoria_moda = "Longe do Rio Charles" if moda == 0 else "Próximo ao Rio Charles"
        
        print(f"\n🎯 MODA IDENTIFICADA:")
        print(f"   → Valor: {moda} ({categoria_moda})")
        print(f"   → Frequência: {freq_moda} bairros")
        print(f"   → Percentual: {perc_moda:.1f}% do total")
        
        # Interpretação
        print(f"\n💡 INTERPRETAÇÃO:")
        if moda == 0:
            print(f"   → A MAIORIA ABSOLUTA dos bairros fica LONGE do Rio Charles")
            print(f"   → Proximidade ao rio é uma característica RARA em Boston")
            print(f"   → Isso pode indicar ESCASSEZ e potencial PREMIUM de valor")
        else:
            print(f"   → A maioria dos bairros fica PRÓXIMA do Rio Charles")
            print(f"   → Proximidade ao rio é comum em Boston")
        
        # Estatísticas complementares
        print(f"\n📈 ESTATÍSTICAS COMPLEMENTARES:")
        print(f"   → Menor frequência: {frequencias.min()} bairros")
        print(f"   → Maior frequência: {frequencias.max()} bairros")
        print(f"   → Razão de concentração: {frequencias.max() / frequencias.min():.1f}:1")
        
        return {
            'variavel': 'CHAS',
            'moda': moda,
            'frequencia_moda': freq_moda,
            'percentual_moda': perc_moda,
            'distribuicao': frequencias.to_dict()
        }

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuração para gráficos
plt.style.use('default')
sns.set_palette("husl")

def carregar_dados():
    """Carrega o dataset Boston Housing"""
    try:
        df = pd.read_csv('HousingData.csv')
        print(f"Dataset carregado com sucesso! Dimensões: {df.shape}")
        return df
    except FileNotFoundError:
        print("Erro: Arquivo 'HousingData.csv' não encontrado!")
        return None

# ==============================================================================
# 2. IDENTIFICAÇÃO DE VARIÁVEIS CATEGÓRICAS
# ==============================================================================

def identificar_categoricas(df):
    """Identifica variáveis categóricas no dataset"""
    print("=== IDENTIFICAÇÃO DE VARIÁVEIS CATEGÓRICAS ===\n")
    
    categoricas = []
    
    # CHAS é a ÚNICA variável verdadeiramente categórica no dataset
    if 'CHAS' in df.columns:
        categoricas.append('CHAS')
        print("✅ CHAS: Única variável categórica do dataset")
        print("   → Tipo: Binária (0 = Longe do Rio Charles, 1 = Próximo ao Rio Charles)")
        print("   → Significado: Proximidade ao Rio Charles em Cambridge")
    
    # Nota sobre outras variáveis
    print(f"\n📝 NOTA IMPORTANTE:")
    print(f"   → Todas as outras variáveis são NUMÉRICAS (contínuas ou discretas)")
    print(f"   → RAD, embora tenha poucos valores únicos, representa índices numéricos")
    print(f"   → Para esta atividade, analisaremos apenas CHAS como categórica")
    
    print(f"\n📊 Variáveis categóricas para análise: {categoricas}")
    return categoricas

def analisar_moda_detalhada(df, variavel):
    """Análise detalhada da moda para uma variável categórica"""
    print(f"\n{'='*60}")
    print(f"ANÁLISE DE MODA - {variavel}")
    print(f"{'='*60}")
    
    # 1. Calcular frequências
    frequencias = df[variavel].value_counts().sort_index()
    porcentagens = df[variavel].value_counts(normalize=True).sort_index() * 100
    
    # 2. Identificar a moda
    moda = df[variavel].mode()
    frequencia_moda = frequencias[moda[0]]
    porcentagem_moda = porcentagens[moda[0]]
    
    # 3. Estatísticas descritivas
    total_observacoes = len(df)
    categorias_diferentes = df[variavel].nunique()
    
    print(f"Total de observações: {total_observacoes}")
    print(f"Categorias diferentes: {categorias_diferentes}")
    print(f"\nMODA: {moda[0]}")
    print(f"Frequência da moda: {frequencia_moda} ({porcentagem_moda:.1f}%)")
    
    # 4. Tabela de frequências completa
    print(f"\nTABELA DE FREQUÊNCIAS:")
    print("-" * 50)
    print(f"{'Categoria':<10} {'Frequência':<12} {'Porcentagem':<12}")
    print("-" * 50)
    
    for categoria in sorted(df[variavel].unique()):
        freq = frequencias[categoria]
        pct = porcentagens[categoria]
        indicador_moda = " ← MODA" if categoria == moda[0] else ""
        print(f"{categoria:<10} {freq:<12} {pct:<11.1f}%{indicador_moda}")
    
    print("-" * 50)
    
    # 5. Interpretação específica por variável
    print(f"\nINTERPRETAÇÃO:")
    
    if variavel == 'CHAS':
        if moda[0] == 0:
            print("• A maioria dos bairros (moda = 0) fica LONGE do Rio Charles")
            print(f"• Apenas {porcentagens[1]:.1f}% dos bairros têm proximidade ao rio")
            print("• Proximidade ao Rio Charles é uma característica RARA")
            print("• Esta raridade pode indicar valor premium para bairros próximos ao rio")
        else:
            print("• A maioria dos bairros (moda = 1) fica PRÓXIMO do Rio Charles")
    
    elif variavel == 'RAD':
        print(f"• O índice de acessibilidade mais comum é {moda[0]}")
        print(f"• {porcentagem_moda:.1f}% dos bairros têm este nível de acessibilidade")
        if moda[0] in [1, 2, 3]:
            print("• Indica que a maioria dos bairros tem acessibilidade BAIXA")
        elif moda[0] in [4, 5, 6, 7]:
            print("• Indica que a maioria dos bairros tem acessibilidade MODERADA")
        else:
            print("• Indica que a maioria dos bairros tem acessibilidade ALTA")
    
    return {
        'variavel': variavel,
        'moda': moda[0],
        'frequencia_moda': frequencia_moda,
        'porcentagem_moda': porcentagem_moda,
        'total_categorias': categorias_diferentes,
        'frequencias': frequencias,
        'porcentagens': porcentagens
    }

def criar_graficos_moda(df, variavel, resultados):
    """Cria gráficos para visualizar a distribuição e moda"""
    
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Gráfico 1: Gráfico de Barras
    categorias = sorted(df[variavel].unique())
    frequencias = [resultados['frequencias'][cat] for cat in categorias]
    cores = ['red' if cat == resultados['moda'] else 'lightblue' for cat in categorias]
    
    bars = axes[0].bar(categorias, frequencias, color=cores, alpha=0.7, edgecolor='black')
    axes[0].set_title(f'Distribuição de Frequências - {variavel}\n(Vermelho = Moda)', 
                     fontsize=14, fontweight='bold')
    axes[0].set_xlabel('Categorias')
    axes[0].set_ylabel('Frequência')
    axes[0].grid(True, alpha=0.3, axis='y')
    
    # Adicionar valores nas barras
    for bar, freq in zip(bars, frequencias):
        height = bar.get_height()
        pct = (freq / len(df)) * 100
        axes[0].text(bar.get_x() + bar.get_width()/2., height + len(df)*0.01,
                    f'{freq}\n({pct:.1f}%)', ha='center', va='bottom', fontweight='bold')
    
    # Destacar a moda
    moda_texto = f"MODA = {resultados['moda']}\n({resultados['porcentagem_moda']:.1f}%)"
    axes[0].text(0.02, 0.98, moda_texto, transform=axes[0].transAxes, 
                fontsize=12, fontweight='bold', verticalalignment='top',
                bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow", alpha=0.8))
    
    # Gráfico 2: Gráfico de Pizza
    labels = [f'{cat}\n({resultados["porcentagens"][cat]:.1f}%)' for cat in categorias]
    explode = [0.1 if cat == resultados['moda'] else 0 for cat in categorias]  # Destacar moda
    
    wedges, texts, autotexts = axes[1].pie(frequencias, labels=labels, explode=explode,
                                          autopct='', startangle=90, colors=cores)
    axes[1].set_title(f'Distribuição Proporcional - {variavel}\n(Destacado = Moda)', 
                     fontsize=14, fontweight='bold')
    
    # Interpretação específica
    if variavel == 'CHAS':
        interpretacao = f"Proximidade ao Rio Charles:\n0 = Longe ({resultados['porcentagens'][0]:.1f}%)\n1 = Próximo ({resultados['porcentagens'][1]:.1f}%)"
    else:
        interpretacao = f"Distribuição da variável {variavel}"
    
    plt.figtext(0.5, 0.02, interpretacao, ha='center', fontsize=11, style='italic')
    
    plt.tight_layout()
    plt.savefig(f'analise_moda_{variavel.lower()}.png', dpi=300, bbox_inches='tight')
    plt.show()

def resumo_geral_modas(resultados_todas):
    """Cria resumo geral de todas as análises de moda"""
    print(f"\n{'='*80}")
    print("RESUMO GERAL - ANÁLISE DE MODAS")
    print(f"{'='*80}")
    
    for resultado in resultados_todas:
        var = resultado['variavel']
        moda = resultado['moda']
        pct = resultado['porcentagem_moda']
        
        print(f"\n{var}:")
        print(f"  Moda: {moda} ({pct:.1f}% dos casos)")
        
        if var == 'CHAS':
            significado = "Longe do Rio Charles" if moda == 0 else "Próximo ao Rio Charles"
            print(f"  Significado: {significado}")
            print(f"  Implicação: {'Proximidade ao rio é rara' if moda == 0 else 'Proximidade ao rio é comum'}")
        
        elif var == 'RAD':
            print(f"  Significado: Índice de acessibilidade = {moda}")
            if moda <= 3:
                nivel = "Baixa"
            elif moda <= 7:
                nivel = "Moderada"
            else:
                nivel = "Alta"
            print(f"  Implicação: Acessibilidade {nivel} é mais comum")

def main():
    """Função principal para executar toda a análise de moda"""
    print("ANÁLISE DE MODA - VARIÁVEIS CATEGÓRICAS")
    print("Dataset: Boston Housing")
    print("="*60)
    
    # 1. Carregar dados
    df = carregar_dados()
    if df is None:
        return
    
    # 2. Identificar variáveis categóricas
    variaveis_categoricas = identificar_categoricas(df)
    
    if not variaveis_categoricas:
        print("\nNenhuma variável categórica identificada no dataset.")
        return
    
    print(f"\nVariáveis categóricas identificadas: {variaveis_categoricas}")
    
    # 3. Analisar moda para cada variável categórica
    resultados_todas = []
    
    for variavel in variaveis_categoricas:
        resultado = analisar_moda_detalhada(df, variavel)
        resultados_todas.append(resultado)
        
        # Criar gráficos
        criar_graficos_moda(df, variavel, resultado)
    
    # 4. Resumo geral
    resumo_geral_modas(resultados_todas)
    
    # 5. Conclusões
    print(f"\n{'='*80}")
    print("CONCLUSÕES DA ANÁLISE DE MODA")
    print(f"{'='*80}")
    print("1. CHAS (Proximidade ao Rio Charles):")
    print("   • Moda = 0 (longe do rio)")
    print("   • 89.3% dos bairros ficam longe do Rio Charles")
    print("   • Proximidade ao rio é característica rara (apenas 6.7%)")
    print("   • Esta raridade pode justificar premium de preço")
    
    if 'RAD' in variaveis_categoricas:
        resultado_rad = next(r for r in resultados_todas if r['variavel'] == 'RAD')
        print(f"\n2. RAD (Acessibilidade):")
        print(f"   • Moda = {resultado_rad['moda']}")
        print(f"   • {resultado_rad['porcentagem_moda']:.1f}% dos bairros têm este nível")
        print(f"   • Padrão dominante de acessibilidade na região")
    
    print(f"\n3. Implicações para o mercado imobiliário:")
    print("   • Características raras (como proximidade ao rio) podem ter valor premium")
    print("   • Padrão modal indica o 'típico' da região")
    print("   • Desvios da moda podem indicar bairros especiais")

if __name__ == "__main__":
    main()