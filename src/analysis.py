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


def handle_missing(df, fill_median, fill_mode):
    for col in fill_median:
        if df[col].isnull().any():
            med = df[col].median()
            df[col] = df[col].fillna(med)
            print(f'  {col}: заполнено медианой ({med:.1f})')

    for col in fill_mode:
        if df[col].isnull().any():
            mode_val = df[col].mode()[0]
            df[col] = df[col].fillna(mode_val)
            print(f'  {col}: заполнено модой ({mode_val})')

    print('После:', df.shape, f'пропусков: {df.isnull().sum().sum()}')

def compute_correlations(df, pairs):

    for c1, c2 in pairs:
        clean = df[[c1, c2]].dropna()
        p_corr, _ = pearsonr(clean[c1], clean[c2])
        s_corr, _ = spearmanr(clean[c1], clean[c2])
        print(f'{c1} vs {c2}:  Пирсон r={p_corr:.3f}  Спирмен p={s_corr:.3f}')

def groupby_stats(df, group, cols):
    print('Средние по видам:')
    print(penguins.groupby(group)[cols].mean().round(1))

if __name__ == "__main__":
    penguins = sns.load_dataset('penguins')
    analyze_missing(penguins)
    handle_missing(penguins, fill_median=['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g'], fill_mode=['sex'])
    compute_correlations(penguins, [('bill_length_mm','flipper_length_mm'), ('flipper_length_mm','body_mass_g'), ('bill_length_mm','bill_depth_mm')])
    print(groupby_stats(penguins, 'species', ['bill_length_mm','body_mass_g']))