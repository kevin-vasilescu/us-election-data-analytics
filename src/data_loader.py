import os
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_election_results(filename: str) -> pd.DataFrame:
    """Load election results CSV from the data directory.

    Parameters
    ----------
    filename : str
        Name of the CSV file inside the data directory.

    Returns
    -------
    pd.DataFrame
        Loaded election results.
    """
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}. Please download it into the data/ directory.")
    return pd.read_csv(path)


def load_demographics(filename: str) -> pd.DataFrame:
    """Load demographic data CSV from the data directory."""
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}. Please download it into the data/ directory.")
    return pd.read_csv(path)
