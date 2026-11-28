from src.data_loader import load_data
from src.analysis import analyze_missing, handle_missing, compute_correlations, groupby_stats
from src.charts import plot_histograms, plot_boxplots, plot_bars,  plot_heatmap, plot_scatter

if __name__ == "__name__":
    penguins = load_data('penguins')
    analyze_missing(penguins)
    handle_missing(penguins, fill_median=['bill_length_mm','bill_depth_mm','flipper_length_mm','body_mass_g'], fill_mode=['sex'])
    compute_correlations(penguins, [('bill_length_mm','flipper_length_mm'), ('flipper_length_mm','body_mass_g'), ('bill_length_mm','bill_depth_mm')])
    print(groupby_stats(penguins, 'species', ['bill_length_mm','body_mass_g']))
    plot_histograms(penguins, ['flipper_length_mm', 'body_mass_g'], hue='species')
    plot_boxplots(penguins, [('species','bill_length_mm'), ('species','body_mass_g')])
    plot_heatmap(penguins)
    plot_scatter(penguins, 'bill_length_mm', 'bill_depth_mm', 'species')
    plot_scatter(penguins, 'flipper_length_mm', 'body_mass_g', 'species')
