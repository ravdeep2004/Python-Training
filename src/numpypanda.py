import pandas as pd
import numpy as np

df = pd.read_csv("matches.csv")

# Basic structure
print(df.shape)
print(df.columns)
print(df.head())
print(df.tail())

# Data types and missing values
print(df.info())
print(df.isna().sum())

# Rows having any missing values
print(df[df.isna().any(axis=1)])

# Duplicate rows
print(df.duplicated().sum())
df = df.drop_duplicates()

# Date handling
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month

# Summary statistics
print(df.describe())

# Unique values
print(df.nunique())
print(df["season"].unique())
print(df["city"].unique())
print(df["team1"].value_counts())
print(df["venue"].value_counts().head(10))

# Player of match analysis
pd.set_option("display.max_rows", None)
print(df[df["player_of_match"] == "MEK Hussey"])

# Toss vs winner
print(pd.crosstab(df["toss_winner"], df["winner"]))

# Matches per season
print(df.groupby("season")["winner"].count())

# Result margin analysis
print(df.groupby("result")["result_margin"].mean())
print(df["result_margin"].max())
print(df["result_margin"].min())

# Team vs team frequency
print(df.groupby(["team1", "team2"]).size().sort_values(ascending=False).head(10))

# Player of match by season
print(df.groupby("season")["player_of_match"].value_counts().head(10))

# Pivot table: season vs winner
print(
    df.pivot_table(
        index="season",
        columns="winner",
        values="id",
        aggfunc="count",
        fill_value=0
    )
)

# Handle missing city
df["city"] = df["city"].fillna("Unknown")

# Super over analysis
print(df["super_over"].value_counts())
print(df[df["super_over"] == "Y"])

# Match type analysis
print(df["match_type"].value_counts())

# City-wise matches
print(df.groupby("city")["id"].count().sort_values(ascending=False).head(10))

# NumPy operations on numeric columns
print(np.mean(df["target_runs"]))
print(np.median(df["target_runs"]))
print(np.max(df["target_runs"]))
print(np.min(df["target_runs"]))
print(np.percentile(df["target_runs"].dropna(), [25, 50, 75]))

print(np.mean(df["result_margin"]))
print(np.std(df["result_margin"]))

# Boolean checks
print((df["target_runs"] < 0).sum())
print((df["target_overs"] > 20).sum())

# Sorting
print(df.sort_values("result_margin", ascending=False).head(10))
print(df.sort_values("date").head())

# Random sampling
print(df.sample(5))

# Memory usage
print(df.memory_usage(deep=True))

# Correlation
print(df.corr(numeric_only=True))