import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


sns.set(style="whitegrid")


def plot_turnout_over_time(df: pd.DataFrame, year_col: str, turnout_col: str, title: str = "Voter Turnout Over Time"):
    """Plot voter turnout over time as a line chart."""
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=df, x=year_col, y=turnout_col, marker="o")
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Turnout (%)")
    plt.tight_layout()
    plt.show()


def plot_state_comparison(df: pd.DataFrame, state_col: str, value_col: str, top_n: int = 10, title: str = "Top States"):
    """Plot a bar chart comparing states by a given value (e.g., turnout)."""
    top_states = df.nlargest(top_n, value_col)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_states, x=value_col, y=state_col, orient="h")
    plt.title(title)
    plt.xlabel(value_col)
    plt.ylabel("State")
    plt.tight_layout()
    plt.show()
