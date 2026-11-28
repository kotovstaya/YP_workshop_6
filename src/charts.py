import matplotlib.pyplot as plt
import seaborn as sns

axes = plt.subplots(1, 2, figsize=(14, 5))

def plot_histograms(tips, cols, axes):

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    sns.histplot(tips[cols[0]], bins=30, kde=True, ax=axes[0], color='steelblue')
    mean_bill = tips[cols[0]].mean()
    med_bill = tips[cols[0]].median()
    axes[0].set_title(f'Счёт (mean={mean_bill:.1f}, median={med_bill:.1f})')

    sns.histplot(tips)
    mean_tip = tips[cols[1]].mean()
    med_tip = tips[cols[1]].median()
    axes[1].set_title(f'Чаевые (mean={mean_tip:.1f}, median={med_tip:.1f})')

    plt.tight_layout()
    plt.show()


def plot_boxplots(tips, cols, axes):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    sns.boxplot(data=tips, x=cols[0], y=cols_2[1], order=['Thur', 'Fri', 'Sat', 'Sun'],
                palette='Set2', ax=axes[0, 0])
    axes[0, 0].set_title('Чаевые по дням')

    sns.boxplot(data=tips, x=cols[3], y=cols_2[4], palette='Set2', ax=axes[0, 1])
    axes[0, 1].set_title('Счёт: обед vs ужин')



def plot_bars(tips, cols, axes):

    tips.groupby(cols[0])[cols[1]].mean().reindex(['Thur', 'Fri', 'Sat', 'Sun']).plot.bar(
        ax=axes[1, 0], color='steelblue', edgecolor='white')
    axes[1, 0].set_title('Средние чаевые по дням')
    axes[1, 0].set_ylabel('Чаевые ($)')
    axes[1, 0].set_xticklabels(axes[1, 0].get_xticklabels(), rotation=0)
    plt.tight_layout()
    plt.show()



def plot_heatmap(tips):
    
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(tips.select_dtypes(include='number').corr(), annot=True, fmt='.2f',
                cmap='RdBu_r', center=0, ax=ax)
    ax.set_title('Корреляционная матрица (Tips)')
    plt.tight_layout()
    plt.show()


def plot_scatter(tips, cols):

    fig, axes = plt.subplots(1, 2, figsize=(16, 5))

    sns.scatterplot(data=tips, x=cols[0], y=cols[1], hue=cols[3],
                    palette=['steelblue', '#e74c3c'], alpha=0.7, ax=axes[0])
    axes[0].set_title('Счёт vs Чаевые (курение)')

    plt.tight_layout()
    plt.show()



