from pathlib import Path

import pandas as pd

def load_titles(path: Path) -> pd.DataFrame:
    """Wczytuje plik titles.csv do DataFrame."""
    return pd.read_csv(path)