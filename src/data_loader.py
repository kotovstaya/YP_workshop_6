import seaborn as sns

def load_data(name)
    tips = sns.load_dataset(name)
    print(f'Размер: {tips.shape}')
    print(f'Столбцы: {list(tips.columns)}\n')
    tips.info()



