import pandas as pd


def clean_data(df: pd.DataFrame, required_cols: list[str]) -> pd.DataFrame:
    """Drop rows that are missing values in any of the required columns."""
    before = len(df)
    df = df.dropna(subset=required_cols).copy()
    print(f"Dropped {before - len(df)} rows with missing required values")
    return df


def column_average(df: pd.DataFrame, column: str) -> float:
    """Return the mean of a numeric column."""
    return df[column].mean()


def average_by_group(df: pd.DataFrame, group_col: str, value_col: str) -> pd.Series:
    """Return the mean of value_col for each category in group_col."""
    return df.groupby(group_col)[value_col].mean().sort_index()


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Return the correlation matrix of all numeric columns."""
    return df.select_dtypes(include="number").corr()