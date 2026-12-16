import pandas as pd
import ast

COLUMNS_TO_DROP = ["imdb_id", "age_certification", "tmdb_popularity", "tmdb_score"]
REQUIRED_COLUMNS = ["title", "description", "imdb_score", "imdb_votes"]
LIST_COLUMNS = ["genres", "production_countries"]

def drop_unused_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa kolumny których nie używamy w analizie."""
    return df.drop(columns=COLUMNS_TO_DROP)

def drop_missing_required(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa wiersze które mają braki danych w wymaganych kolumnach."""
    return df.dropna(subset=REQUIRED_COLUMNS)

def drop_duplicate_titles(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa duplikaty tytułów."""
    return df.drop_duplicates(subset="id")

def drop_empty_genres(df: pd.DataFrame) -> pd.DataFrame:
    """Usuwa tytuły bez przypisanego gatunku."""
    has_genre = df["genres"].str.len() > 0
    return df[has_genre]

def mark_zero_runtime_as_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Zamienia runtime równy 0 na brak danych."""
    df = df.copy()
    df["runtime"] = df["runtime"].mask(df["runtime"] == 0)
    return df

def clean_titles(df: pd.DataFrame) -> pd.DataFrame:
    """Główna funkcja czyszcząca dane, wywołuje po kolei kolejne kroki czyszczenia."""
    df = drop_unused_columns(df)
    df = drop_missing_required(df)
    df = drop_duplicate_titles(df)
    df = parse_list_columns(df)
    df = drop_empty_genres(df)
    df = mark_zero_runtime_as_missing(df)
    return df.reset_index(drop=True)

def parse_list_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Zamienia tekst dataseta "['drama', 'crime']" na listy pythona."""
    df = df.copy()
    for column in LIST_COLUMNS:
        df[column] = df[column].apply(ast.literal_eval)
    return df