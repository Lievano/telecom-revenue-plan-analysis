"""Statistical testing helpers for telecom plan revenue analysis."""

from __future__ import annotations

import pandas as pd
from scipy import stats


def welch_ttest(group_a: pd.Series, group_b: pd.Series):
    """Run Welch's independent two-sample t-test.

    Welch's test is used because plan and region groups can have unequal sample sizes
    and unequal variances.
    """
    a = group_a.dropna()
    b = group_b.dropna()
    return stats.ttest_ind(a, b, equal_var=False)


def summarize_by_group(df: pd.DataFrame, group_col: str, value_col: str = "revenue") -> pd.DataFrame:
    """Return count, mean, median, variance, and standard deviation by group."""
    return (
        df.groupby(group_col)[value_col]
        .agg(["count", "mean", "median", "var", "std"])
        .sort_values("mean", ascending=False)
        .round(2)
    )


def classify_ny_nj(city: str) -> str:
    """Classify a city as NY-NJ metro area or Other."""
    if isinstance(city, str) and "NY-NJ" in city:
        return "NY-NJ"
    return "Other"
