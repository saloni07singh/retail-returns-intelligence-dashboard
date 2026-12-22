
from typing import Any
import pandas as pd


def analyze_returns(df: pd.DataFrame) -> dict[str, Any]:
    """Calculate overall and regional retail return statistics."""

    total_orders = len(df)

    returned_df = df[
        df["return_status"] == "Returned"
    ]

    returned_orders = len(returned_df)

    return_rate = (
        (returned_orders / total_orders) * 100
        if total_orders > 0
        else 0.0
    )

    total_by_region = (
        df.groupby("region")
        .size()
        .rename("total_orders")
    )

    returns_by_region = (
        returned_df.groupby("region")
        .size()
        .rename("returns")
    )

    summary = pd.concat(
        [total_by_region, returns_by_region],
        axis=1
    ).fillna(0)

    summary["returns"] = summary["returns"].astype(int)

    summary["return_rate_pct"] = (
        summary["returns"] /
        summary["total_orders"] * 100
    ).round(2)

    summary = (
        summary.reset_index()
        .sort_values(
            ["returns", "region"],
            ascending=[False, True]
        )
    )

    if returned_orders > 0:
        top_region = str(summary.iloc[0]["region"])
        top_region_returns = int(summary.iloc[0]["returns"])
    else:
        top_region = None
        top_region_returns = 0

    return {
        "total_orders": total_orders,
        "returned_orders": returned_orders,
        "return_rate": round(return_rate, 2),
        "region_summary": summary,
        "top_region": top_region,
        "top_region_returns": top_region_returns
    }


def filter_by_region(
    df: pd.DataFrame,
    region: str
) -> pd.DataFrame:
    """Filter retail records by region."""

    if region == "All Regions":
        return df.copy()

    return df[df["region"] == region].copy()
