import pandas as pd

df = pd.read_csv('HousingData.csv')

# Verificar correlação da variável B especificamente
b_corr = df['B'].corr(df['MEDV'])
print(f'Correlação B vs MEDV: {b_corr:.3f}')

# Verificar posição real de B no ranking
corr_ranking = df.corr()['MEDV'].abs().sort_values(ascending=False)
print('\nRanking completo por correlação absoluta:')
for i, (var, corr) in enumerate(corr_ranking.items()):
    if var != 'MEDV':
        actual_corr = df[var].corr(df['MEDV'])
        print(f'{i+1:2d}. {var:8s}: r = {actual_corr:6.3f} (|r| = {corr:.3f})')