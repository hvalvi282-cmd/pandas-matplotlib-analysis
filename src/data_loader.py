import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Load a CSV file and print a short summary of its contents."""
    df = pd.read_csv(path)
    print(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns from {path}")
    print("Missing values per column:")
    print(df.isna().sum())
    print()
    return df