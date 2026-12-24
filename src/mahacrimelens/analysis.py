import pandas as pd

def total_cases(df: pd.DataFrame) -> int:
    return int(df["cases"].sum())

def yearly_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("year", as_index=False)["cases"]
              .sum()
              .sort_values("year"))

def district_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("district", as_index=False)["cases"]
              .sum()
              .sort_values("cases", ascending=False))

def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("crime_category", as_index=False)["cases"]
              .sum()
              .sort_values("cases", ascending=False))
