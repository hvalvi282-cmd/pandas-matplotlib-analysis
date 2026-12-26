import matplotlib.pyplot as plt
import pandas as pd


def _save(fig, path: str) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved chart to {path}")


def plot_bar(series: pd.Series, title: str, xlabel: str, ylabel: str, path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(series.index.astype(str), series.values, color="steelblue")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    _save(fig, path)


def plot_scatter(df: pd.DataFrame, x_col: str, y_col: str, path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df[x_col], df[y_col], alpha=0.5, color="darkorange")
    ax.set_title(f"{x_col} vs {y_col}")
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    _save(fig, path)


def plot_heatmap(corr: pd.DataFrame, path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    fig.colorbar(im, ax=ax)

    ax.set_xticks(range(len(corr.columns)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticks(range(len(corr.columns)))
    ax.set_yticklabels(corr.columns)

    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)

    ax.set_title("Correlation Heatmap")
    _save(fig, path)