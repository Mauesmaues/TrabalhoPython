import pandas as pd
import numpy as np

# Carregar dados
df = pd.read_csv('HousingData.csv')

print('=== VERIFICAÇÃO DOS DADOS REAIS ===')
print(f'Dimensões: {df.shape}')
print(f'Colunas: {list(df.columns)}')
print()

print('=== ESTATÍSTICAS DESCRITIVAS (SLIDE 2) ===')
desc = df.describe()
for col in ['MEDV', 'CRIM', 'RM', 'AGE', 'NOX', 'DIS', 'B', 'LSTAT']:
    if col in df.columns:
        print(f'{col}: Média={desc[col]["mean"]:.2f}, Mediana={df[col].median():.2f}, Std={desc[col]["std"]:.2f}')

print()
print('=== QUARTIS ESPECÍFICOS (SLIDE 3) ===')
for col in ['MEDV', 'CRIM', 'B', 'LSTAT']:
    if col in df.columns:
        q1, q2, q3 = df[col].quantile([0.25, 0.5, 0.75])
        iqr = q3 - q1
        print(f'{col}: Q1={q1:.2f}, Q2={q2:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}')

print()
print('=== ANÁLISE CATEGÓRICA (SLIDE 4) ===')
if 'CHAS' in df.columns:
    chas_counts = df['CHAS'].value_counts()
    print(f'CHAS distribuição: {dict(chas_counts)}')
    for val, count in chas_counts.items():
        pct = (count/len(df))*100
        print(f'  CHAS={val}: {count} ({pct:.1f}%)')

print()
print('=== TOP 6 CORRELAÇÕES COM MEDV (SLIDE 6) ===')
if 'MEDV' in df.columns:
    corr_medv = df.corr()['MEDV'].abs().sort_values(ascending=False)
    print("Ranking por força absoluta:")
    for i, (var, corr) in enumerate(corr_medv.items()):
        if var != 'MEDV' and i <= 6:
            actual_corr = df[var].corr(df['MEDV'])
            print(f'{i}. {var}: r = {actual_corr:.3f} (|r| = {corr:.3f})')