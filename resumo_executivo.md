# RELATÓRIO EXECUTIVO - ANÁLISE BOSTON HOUSING DATASET
## Atividade Avaliativa 1º Bimestre

### 📊 RESUMO DA ANÁLISE

**Dataset:** Boston Housing Data
**Observações:** 506 registros
**Variáveis:** 14 colunas (13 preditoras + 1 target)
**Target:** MEDV (valor mediano das casas em $1000s)

---

## 🎯 ANÁLISES REALIZADAS

### 1. CONCENTRAÇÃO E DISTRIBUIÇÃO
**Principais achados estatísticos:**
- **MEDV (Preços):** Média $22.53k, Mediana $21.20k
- **CRIM (Crime):** Alta variabilidade (CV > 100%)
- **RM (Quartos):** Distribuição normal (média 6.28 quartos)
- **AGE (Idade):** Distribuição uniforme
- **DIS (Distância):** Assimétrica à direita

### 2. COLUNAS CATEGÓRICAS
**CHAS (Proximidade Rio Charles):**
- 94.1% das propriedades NÃO estão próximas ao rio
- 5.9% estão próximas ao rio
- **Moda:** 0 (não próximo ao rio)

### 3. CORRELAÇÕES PRINCIPAIS
**Correlações FORTES (|r| ≥ 0.7):**
- **RAD vs TAX:** r = 0.910 (Muito forte positiva) ✅ Significativa
- **NOX vs DIS:** r = -0.769 (Forte negativa) ✅ Significativa

**Correlações MODERADAS com PREÇOS:**
- **LSTAT vs MEDV:** r = -0.738 (Forte negativa) 
  - *Menor status socioeconômico = Preços menores*
- **RM vs MEDV:** r = 0.695 (Moderada positiva)
  - *Mais quartos = Preços maiores*
- **PTRATIO vs MEDV:** r = -0.508 (Moderada negativa)
  - *Maior proporção aluno/professor = Preços menores*

---

## 💡 HIPÓTESES COMPARATIVAS TESTADAS

### ✅ HIPÓTESE 1: Rio Charles vs Preços
- **Próximo ao rio:** $28.44k (média)
- **Longe do rio:** $22.09k (média)
- **Diferença:** +$6.35k (29% mais caro)
- **Teste t:** p < 0.001 → **SIGNIFICATIVA**

### ✅ HIPÓTESE 2: Criminalidade vs Preços
- **Crime baixo:** $33.20k
- **Crime alto:** $11.97k
- **Diferença:** -$21.23k (64% mais barato)

### ✅ HIPÓTESE 3: Qualidade do Ar vs Preços
- **Ar bom:** $24.89k
- **Ar ruim:** $19.25k
- **Diferença:** -$5.64k (23% mais barato)

### ✅ HIPÓTESE 4: Acessibilidade vs Preços
- **Correlação RAD vs MEDV:** r = 0.250
- **Interpretação:** Relação fraca positiva

---

## 📈 PRINCIPAIS INSIGHTS

1. **FATORES DE VALORIZAÇÃO:**
   - Proximidade ao Rio Charles (+29%)
   - Maior número de quartos
   - Menor criminalidade
   - Melhor qualidade do ar

2. **FATORES DE DESVALORIZAÇÃO:**
   - Alto índice de criminalidade (-64%)
   - Baixo status socioeconômico
   - Pior qualidade do ar
   - Maior proporção aluno/professor

3. **PADRÕES DE DISTRIBUIÇÃO:**
   - Preços seguem distribuição normal
   - Crime tem distribuição muito assimétrica
   - Idade das construções é uniforme

---

## 🎨 GRÁFICOS GERADOS

1. **boxplots_quartis_finais.png** - Análise de quartis
2. **histogramas_finais.png** - Distribuições
3. **matriz_correlacao_final.png** - Correlações completas
4. **dispersao_correlacoes_fortes.png** - Relações lineares
5. **hipoteses_comparativas.png** - Testes de hipóteses

---

## ✅ CRITÉRIOS ATENDIDOS

- [x] Análises relatadas numericamente
- [x] Gráficos para análise de quartis
- [x] Hipóteses comparativas demonstradas
- [x] Correlações com valor, direção, força e confirmação
- [x] Acompanhamento de gráficos
- [x] Código disponibilizado

---

## 🎤 CONCLUSÕES PARA APRESENTAÇÃO

**O mercado imobiliário de Boston é influenciado principalmente por:**
1. **Localização** (proximidade ao rio)
2. **Segurança** (baixa criminalidade) 
3. **Qualidade ambiental** (ar limpo)
4. **Características físicas** (número de quartos)
5. **Perfil socioeconômico** da região

**Recomendação:** Investidores devem priorizar áreas com baixa criminalidade, próximas ao rio Charles, com boa qualidade do ar e alto status socioeconômico.