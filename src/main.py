"""Analyse the Uppsala weather data.

Install the dependencies with 'pip install -r requirements.txt'.
Run from the project root with 'python src/main.py'.
"""

import pandas as pd


def read_data(filename="data/uppsala_tm_1722-2022.dat"):
    """Read the weather data from file."""
    return pd.read_csv(filename, sep=r"\s+", header=None)


def main():
    """Run the analysis."""
    print(read_data())  # noqa: T201


if __name__ == "__main__":
    main()
