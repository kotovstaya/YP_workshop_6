from src.data_loader import load_data
from src.analysis import analyze_missing, handle_missing, compute_correlations, groupby_stats
from src.charts import plot_histograms, plot_boxplots, plot_bars,  plot_heatmap, plot_scatter

if __name__ == "__main__":

    name = "tips"

    load_data(name = name)

    cols = ['total_bill', 'tip']
    plot_histograms(tips = tips, cols = cols)

    cols = ['day','tip', 'time','total_bill']

    plot_boxplots(tips = tips, cols = cols)
    cols=['day', 'tis']
    plot_bars(tips = tips, cols=cols)
    cols=[ 'smoker', 'tip']
    plot_bars(tips = tips, cols=cols)


    plot_heatmap(tips = tips)


    cols=['total_bill', 'tip', 'smoker']
    plot_scatter(tips = tips, cols = cols)
    cols=['total_bill', 'tip', 'time']
    plot_scatter(tips = tips, cols = cols)

