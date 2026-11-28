import matplotlib.pyplot as plt
import seaborn as sns


def plot_histograms(penguins, x_data, hue='species'):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    sns.histplot(data=penguins, x=x_data[0], hue=hue, bins=25, alpha=0.6, ax=axes[0])
    axes[0].set_title('Длина ласт по видам')

    sns.histplot(data=penguins, x=x_data[1], hue=hue, bins=25, alpha=0.6, ax=axes[1])
    axes[1].set_title('Масса тела по видам')

    plt.tight_layout()
    plt.show()


def plot_boxplots(penguins, x_y_data):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    sns.boxplot(data=penguins, x=x_y_data[0][0], y=x_y_data[0][1], palette='Set2', ax=axes[0, 0])
    axes[0, 0].set_title('Длина клюва по видам')

    sns.boxplot(data=penguins, x=x_y_data[1][0], y=x_y_data[1][1], palette='Set2', ax=axes[0, 1])
    axes[0, 1].set_title('Масса тела по видам')

    sns.violinplot(data=penguins, x=x_y_data[1][0], y=x_y_data[1][1],
                palette='Set2', inner='quartile', ax=axes[1, 0])
    axes[1, 0].set_title('Масса тела (violin)')

    penguins['species'].value_counts().plot.bar(
        ax=axes[1, 1], color='steelblue', edgecolor='white')
    axes[1, 1].set_title('Количество по видам')
    axes[1, 1].set_xticklabels(axes[1, 1].get_xticklabels(), rotation=0)

    plt.tight_layout()
    plt.show()


def plot_heatmap(penguins):
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(penguins.select_dtypes(include='number').corr(), annot=True, fmt='.2f',
                cmap='RdBu_r', center=0, ax=ax)
    ax.set_title('Корреляционная матрица (Penguins)')
    plt.tight_layout()
    plt.show()


def plot_scatter(penguins, x_data, y_data, hue):
    fig, axes = plt.subplots(1, 2, figsize=(16, 5))

    sns.scatterplot(data=penguins, x=x_data, y=y_data,
                    hue=hue, palette='Set2', alpha=0.7, ax=axes[0])
    axes[0].set_title('Длина vs Глубина клюва (парадокс Симпсона!)')

    sns.scatterplot(data=penguins, x=x_data, y=y_data,
                    hue=hue, palette='Set2', alpha=0.7, ax=axes[1])
    axes[1].set_title('Ласты vs Масса')

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    penguins = sns.load_dataset('penguins')

    plot_histograms(penguins, ['flipper_length_mm', 'body_mass_g'], hue='species')

    plot_boxplots(penguins, [('species','bill_length_mm'), ('species','body_mass_g')])

    plot_heatmap(penguins)

    plot_scatter(penguins, 'bill_length_mm', 'bill_depth_mm', 'species')
    plot_scatter(penguins, 'flipper_length_mm', 'body_mass_g', 'species')
