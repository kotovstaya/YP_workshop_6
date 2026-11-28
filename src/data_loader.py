import seaborn as sns

def load_data(name):
    dataset = sns.load_dataset(name)
    print(f'Размер: {dataset.shape}')
    print(f'Столбцы: {list(dataset.columns)}\n')
    dataset.info()

    return dataset

if __name__ == "__name__":
    penguins = load_data('penguins')
