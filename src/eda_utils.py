import pandas as pd
import numpy as np
from scipy import stats

def load_parse(path):
    df = pd.read_csv(path, parse_dates=["Timestamp"], dayfirst=False)
    df = df.sort_values("Timestamp").reset_index(drop=True)
    return df

def summary_stats(df):
    return df.describe(include="all")

def missing_report(df):
    total = len(df)
    miss = df.isna().sum()
    pct = (miss / total * 100).round(2)
    return pd.DataFrame({"missing": miss, "pct": pct}).sort_values("pct", ascending=False)

def zscore_flag(df, cols):
    z = np.abs(stats.zscore(df[cols].fillna(df[cols].median())))
    # returns boolean mask for any col with |z|>3
    mask = (z > 3).any(axis=1)
    return mask

def impute_median(df, cols):
    for c in cols:
        df[c] = df[c].fillna(df[c].median())
    return df
