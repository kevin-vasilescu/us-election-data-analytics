import pandas as pd

from src.data_loader import load_election_results
from src.cleaning import standardize_state_names, filter_year_range


def main():
    # Example workflow: adjust the filename to match your dataset.
    election_df = load_election_results("presidential_election_results.csv")
    election_df = standardize_state_names(election_df, state_col="state")

    # Filter to a specific range of years, e.g., 2000–2024.
    if "year" in election_df.columns:
        election_df = filter_year_range(election_df, year_col="year", start_year=2000, end_year=2024)

    # Print basic summary.
    print("Rows:", len(election_df))
    print("Columns:", list(election_df.columns))
    print(election_df.head())


if __name__ == "__main__":
    main()
