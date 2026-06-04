"""
Rule-based recommendations engine.
Each rule returns a list of Recommendation dicts.
"""
from dataclasses import dataclass, field
from typing import Literal
import pandas as pd


Severity = Literal["HIGH", "MEDIUM", "LOW"]


@dataclass
class Recommendation:
    title: str
    description: str
    severity: Severity
    estimated_savings_usd: float | None = None
    warehouse: str | None = None
    tags: list[str] = field(default_factory=list)


def check_idle_warehouses(metering_df: pd.DataFrame) -> list[Recommendation]:
    """Flag warehouses that ran > 2 hrs with no auto-suspend savings."""
    # TODO: join with WAREHOUSE_EVENTS to detect missing auto-suspend config
    return []


def check_large_scans(query_df: pd.DataFrame) -> list[Recommendation]:
    """Flag queries scanning > 1 TB without result caching or clustering."""
    recs = []
    tb = 1024 ** 4
    big_scans = query_df[query_df["bytes_scanned"] > tb]
    for _, row in big_scans.iterrows():
        recs.append(Recommendation(
            title="Large table scan detected",
            description=(
                f"Query {row['query_id']} scanned "
                f"{row['bytes_scanned'] / tb:.1f} TB. "
                "Consider adding a clustering key or result cache."
            ),
            severity="HIGH",
            warehouse=row.get("warehouse_name"),
            tags=["query", "clustering"],
        ))
    return recs


def check_storage_growth(storage_df: pd.DataFrame, threshold_pct: float = 20.0) -> list[Recommendation]:
    """Flag databases growing more than threshold_pct MoM."""
    recs = []
    for db, grp in storage_df.groupby("database_name"):
        grp = grp.sort_values("usage_month")
        if len(grp) < 2:
            continue
        latest, prev = grp.iloc[-1]["average_database_tb"], grp.iloc[-2]["average_database_tb"]
        if prev > 0:
            growth = (latest - prev) / prev * 100
            if growth >= threshold_pct:
                recs.append(Recommendation(
                    title=f"Storage growing fast: {db}",
                    description=f"{db} grew {growth:.1f}% MoM ({prev:.2f} TB → {latest:.2f} TB).",
                    severity="MEDIUM" if growth < 50 else "HIGH",
                    tags=["storage", "growth"],
                ))
    return recs


def get_all_recommendations(
    metering_df: pd.DataFrame,
    query_df: pd.DataFrame,
    storage_df: pd.DataFrame,
) -> list[Recommendation]:
    recs = []
    recs.extend(check_idle_warehouses(metering_df))
    recs.extend(check_large_scans(query_df))
    recs.extend(check_storage_growth(storage_df))
    return sorted(recs, key=lambda r: {"HIGH": 0, "MEDIUM": 1, "LOW": 2}[r.severity])
