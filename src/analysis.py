import pandas as pd
from scipy.stats import pearsonr, spearmanr

def analyze_missing(df): 
    missing = df.isnull().sum()
    missing_pct = (df.isnull().mean() * 100).round(1)
    missing_df = pd.DataFrame({'Пропуски': missing, '%': missing_pct})
    missing_with = missing_df[missing_df['Пропуски'] > 0]
    if len(missing_with) > 0:
        print('Пропуски:')
        print(missing_with.sort_values('%', ascending=False))
    else:
        print('Пропусков нет')

    print(f'\nВсего строк с пропусками: {df.isnull().any(axis=1).sum()} из {len(df)}')

    print('\n=== Числовые столбцы ===')
    print(df.describe().round(2))
    print('\n=== Категориальные столбцы ===')
    print(df.describe(include=['object', 'category']))

if __name__ == "__main__":
    analyze_missing(sns.load_dataset('penguins'))