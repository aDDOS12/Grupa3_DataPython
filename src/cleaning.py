import pandas as pd

COLUMNS_TO_DROP = ["imdb_id", "age_certification", "tmdb_popularity", "tmdb_score"]
REQUIRED_COLUMNS = ["title", "description", "imdb_score", "imdb_votes"]

def drop_unused_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa kolumny których nie używamy w analizie."""
    return df.drop(columns=COLUMNS_TO_DROP)

def drop_missing_required(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa wiersze które mają braki danych w wymaganych kolumnach."""
    return df.dropna(subset=REQUIRED_COLUMNS)

def drop_duplicate_titles(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa duplikaty tytułów."""
    return df.drop_duplicates(subset="id")

def clean_titles(df: pd.DataFrame) -> pd.DataFrame:
    """Główna funkcja czyszcząca dane, wywołuje po kolei kolejne kroki czyszczenia."""
    df = drop_unused_columns(df)
    df = drop_missing_required(df)
    df = drop_duplicate_titles(df)
    return df.reset_index(drop=True)