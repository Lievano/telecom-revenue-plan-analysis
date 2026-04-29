"""Revenue preparation utilities for Megaline plan analysis."""

from __future__ import annotations

import numpy as np
import pandas as pd


def add_month(df: pd.DataFrame, date_col: str) -> pd.DataFrame:
    """Return a copy of ``df`` with a YYYY-MM month column derived from ``date_col``."""
    out = df.copy()
    out[date_col] = pd.to_datetime(out[date_col], errors="coerce")
    out["month"] = out[date_col].dt.to_period("M").astype(str)
    return out


def prepare_monthly_usage(
    calls: pd.DataFrame,
    internet: pd.DataFrame,
    messages: pd.DataFrame,
) -> pd.DataFrame:
    """Aggregate calls, internet usage, and messages at user-month level.

    Business rules:
    - Each call is rounded up to the next full minute.
    - Internet is summed by month and then rounded up to full GB.
    """
    calls = add_month(calls, "call_date")
    internet = add_month(internet, "session_date")
    messages = add_month(messages, "message_date")

    calls["duration_rounded"] = np.ceil(calls["duration"]).astype(int)

    call_monthly = (
        calls.groupby(["user_id", "month"], as_index=False)
        .agg(calls_count=("id", "count"), minutes=("duration_rounded", "sum"))
    )

    internet_monthly = (
        internet.groupby(["user_id", "month"], as_index=False)
        .agg(mb_used=("mb_used", "sum"))
    )
    internet_monthly["gb_used"] = np.ceil(internet_monthly["mb_used"] / 1024).astype(int)

    message_monthly = (
        messages.groupby(["user_id", "month"], as_index=False)
        .agg(messages_count=("id", "count"))
    )

    monthly = (
        call_monthly.merge(internet_monthly, on=["user_id", "month"], how="outer")
        .merge(message_monthly, on=["user_id", "month"], how="outer")
    )

    return monthly.fillna(
        {
            "calls_count": 0,
            "minutes": 0,
            "mb_used": 0,
            "gb_used": 0,
            "messages_count": 0,
        }
    )


def calculate_monthly_revenue(
    monthly_usage: pd.DataFrame,
    users: pd.DataFrame,
    plans: pd.DataFrame,
) -> pd.DataFrame:
    """Attach user plan metadata and calculate monthly revenue per user.

    The output is the canonical analytical table used throughout the project.
    """
    monthly = (
        monthly_usage.merge(users[["user_id", "city", "plan"]], on="user_id", how="left")
        .merge(plans, left_on="plan", right_on="plan_name", how="left")
    )

    monthly["extra_minutes"] = (monthly["minutes"] - monthly["minutes_included"]).clip(lower=0)
    monthly["extra_messages"] = (
        monthly["messages_count"] - monthly["messages_included"]
    ).clip(lower=0)
    monthly["extra_gb"] = (
        monthly["gb_used"] - monthly["mb_per_month_included"] / 1024
    ).clip(lower=0)

    monthly["revenue"] = (
        monthly["usd_monthly_pay"]
        + monthly["extra_minutes"] * monthly["usd_per_minute"]
        + monthly["extra_messages"] * monthly["usd_per_message"]
        + monthly["extra_gb"] * monthly["usd_per_gb"]
    )

    return monthly


def build_monthly_revenue_table(
    calls: pd.DataFrame,
    internet: pd.DataFrame,
    messages: pd.DataFrame,
    users: pd.DataFrame,
    plans: pd.DataFrame,
) -> pd.DataFrame:
    """Build the final user-month revenue table from raw Megaline tables."""
    monthly_usage = prepare_monthly_usage(calls, internet, messages)
    return calculate_monthly_revenue(monthly_usage, users, plans)
