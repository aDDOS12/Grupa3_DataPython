from pathlib import Path

import pandas as pd

from src.cleaning import clean_titles
from src.load_data import load_titles

PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "titles.csv"

def main() -> None:
    pd.set_option("display.max_columns", None)

    raw_df = load_titles(DATA_PATH)
    df = clean_titles(raw_df)

    print("Przed czyszczeniem:", raw_df.shape)
    print("Po czyszczeniu:   ", df.shape)
    print("\nBraki danych po czyszczeniu:")
    print(df.isna().sum())

if __name__ == "__main__":
    main()