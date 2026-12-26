import os

from src.data_loader import load_csv
from src.analysis import clean_data, column_average, average_by_group, correlation_matrix
from src.visualizations import plot_bar, plot_scatter, plot_heatmap

# ---- Configuration: change these to match your dataset ----
DATA_PATH = "data/train.csv"
TARGET_COL = "SalePrice"                                   # numeric column to average
GROUP_COL = "BedroomAbvGr"                                 # category for the bar chart
X_COL = "GrLivArea"                                        # x-axis for the scatter plot
REQUIRED_COLS = ["SalePrice", "GrLivArea", "BedroomAbvGr"] # rows missing these are dropped
OUTPUT_DIR = "output"                                      # where to save charts

def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = load_csv(DATA_PATH)
    df = clean_data(df, REQUIRED_COLS)

    # 1. Average of the selected column
    avg = column_average(df, TARGET_COL)
    print(f"\nAverage {TARGET_COL}: {avg:,.2f}\n")

    # 2. Bar chart: average target by category
    group_avg = average_by_group(df, GROUP_COL, TARGET_COL)
    plot_bar(
        group_avg,
        title=f"Average {TARGET_COL} by {GROUP_COL}",
        xlabel=GROUP_COL,
        ylabel=f"Average {TARGET_COL}",
        path=f"{OUTPUT_DIR}/bar_chart.png",
    )

    # 3. Scatter plot: x vs target
    plot_scatter(df, X_COL, TARGET_COL, f"{OUTPUT_DIR}/scatter_plot.png")

    # 4. Heatmap of correlations
    corr = correlation_matrix(df)
    plot_heatmap(corr, f"{OUTPUT_DIR}/heatmap.png")

    # 5. Printed correlations with the target, for your insights
    print(f"\nCorrelation with {TARGET_COL}:")
    print(corr[TARGET_COL].sort_values(ascending=False).round(2))


if __name__ == "__main__":
    main()