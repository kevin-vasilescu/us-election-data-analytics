import pandas as pd


def standardize_state_names(df: pd.DataFrame, state_col: str = "state") -> pd.DataFrame:
    """Standardize US state names to title case and strip whitespace.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe.
    state_col : str
        Column name containing state names or abbreviations.

    Returns
    -------
    pd.DataFrame
        Dataframe with cleaned state column.
    """
    df = df.copy()
    df[state_col] = df[state_col].astype(str).str.strip().str.title()
    return df


def filter_year_range(df: pd.DataFrame, year_col: str, start_year: int, end_year: int) -> pd.DataFrame:
    """Filter dataframe to a range of years inclusive."""
    mask = (df[year_col] >= start_year) & (df[year_col] <= end_year)
    return df.loc[mask].copy()
