from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "bedtime_screentime_sleep_debt.csv"
PLOTS_DIR = Path(__file__).resolve().parents[2] / "src" / "ML_training" / "plots"

TARGET = "next_day_fatigue_score"
ID_COL = "user_id"
CATEGORICAL_COLS = ["gender", "occupation_type", "chronotype", "primary_bedtime_app", "sleep_debt_category"]
CATEGORICAL_FEATURES = ["gender", "occupation_type", "chronotype", "primary_bedtime_app"]
GROUP_COLS = ["gender", "occupation_type", "primary_bedtime_app"]

sns.set_theme(style="whitegrid")


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    return pd.read_csv(path)


def numerical_columns(df: pd.DataFrame) -> list[str]:
    return [str(c) for c in df.select_dtypes(include=np.number).columns if c != ID_COL]


def plot_numerical_correlation(df: pd.DataFrame, out_dir: Path = PLOTS_DIR) -> None:
    num_cols = numerical_columns(df)
    corr = pd.DataFrame(df[num_cols], dtype=float).corr()

    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.5,
        annot_kws={"size": 8},
        ax=ax,
    )
    ax.set_title("Numerical Feature Correlation Matrix")
    fig.tight_layout()
    fig.savefig(out_dir / "correlation_numerical.png", dpi=150)
    plt.close(fig)


def plot_correlation_with_target_by_group(
    df: pd.DataFrame,
    group_col: str,
    out_dir: Path = PLOTS_DIR,
) -> None:
    num_cols = [c for c in numerical_columns(df) if c != TARGET]
    groups = sorted(df[group_col].dropna().unique())
    n_cols = 3
    n_rows = int(np.ceil(len(groups) / n_cols))

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(5 * n_cols, 4 * n_rows), squeeze=False)
    for ax, group in zip(axes.flat, groups):
        subset = df[df[group_col] == group]
        corr = pd.DataFrame(subset[num_cols + [TARGET]], dtype=float).corr()[TARGET].drop(TARGET)
        corr = pd.Series(corr.to_numpy(), index=corr.index).sort_values()
        sns.barplot(x=corr.values, y=corr.index, hue=corr.index, palette="coolwarm", legend=False, ax=ax)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.set_title(f"{group_col} = {group} (n={len(subset)})", fontsize=10)
        ax.set_xlabel(f"Correlation with {TARGET}")
        ax.set_ylabel("")
        ax.tick_params(axis="y", labelsize=8)

    for ax in list(axes.flat)[len(groups):]:
        ax.set_visible(False)

    fig.suptitle(f"Correlation with {TARGET} by {group_col}", fontsize=14)
    fig.tight_layout()
    fig.savefig(out_dir / f"correlation_with_target_by_{group_col}.png", dpi=150)
    plt.close(fig)


def plot_feature_histograms(df: pd.DataFrame, out_dir: Path = PLOTS_DIR) -> None:
    num_cols = numerical_columns(df)
    n_cols = 4
    n_rows = int(np.ceil(len(num_cols) / n_cols))

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(5 * n_cols, 3.5 * n_rows), squeeze=False)
    for ax, col in zip(axes.flat, num_cols):
        sns.histplot(data=df, x=col, bins=30, kde=True, ax=ax, color="steelblue")
        ax.set_title(col, fontsize=10)
        ax.set_xlabel("")
        ax.set_ylabel("Count")

    for ax in list(axes.flat)[len(num_cols):]:
        ax.set_visible(False)

    fig.suptitle("Numerical Feature Distributions", fontsize=14)
    fig.tight_layout()
    fig.savefig(out_dir / "histograms_numerical.png", dpi=150)
    plt.close(fig)


def plot_categorical_histograms(df: pd.DataFrame, out_dir: Path = PLOTS_DIR) -> None:
    n_cols = 2
    n_rows = int(np.ceil(len(CATEGORICAL_COLS) / n_cols))

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(7 * n_cols, 4 * n_rows), squeeze=False)
    for ax, col in zip(axes.flat, CATEGORICAL_COLS):
        order = df[col].value_counts().index
        sns.countplot(data=df, y=col, order=order, hue=col, palette="viridis", legend=False, ax=ax)
        ax.set_title(col, fontsize=10)
        ax.set_xlabel("Count")
        ax.set_ylabel("")

    for ax in list(axes.flat)[len(CATEGORICAL_COLS):]:
        ax.set_visible(False)

    fig.suptitle("Categorical Feature Distributions", fontsize=14)
    fig.tight_layout()
    fig.savefig(out_dir / "histograms_categorical.png", dpi=150)
    plt.close(fig)


def main() -> None:
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    df = load_data()

    plot_numerical_correlation(df)
    for group_col in GROUP_COLS:
        plot_correlation_with_target_by_group(df, group_col)
    plot_feature_histograms(df)
    plot_categorical_histograms(df)

    print(f"Plots saved to {PLOTS_DIR}")


if __name__ == "__main__":
    main()
