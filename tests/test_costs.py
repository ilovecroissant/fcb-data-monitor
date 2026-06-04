"""
Unit tests for app/services/costs.py
Run with: pytest tests/test_costs.py
"""
import pandas as pd
import pytest
from unittest.mock import patch
from app.services.costs import get_warehouse_costs, get_top_users, get_storage_trends


MOCK_METERING = pd.DataFrame({
    "warehouse_name": ["WH_A", "WH_B"],
    "usage_date": ["2026-05-01", "2026-05-01"],
    "credits_used": [10.0, 5.0],
    "cost_usd": [30.0, 15.0],
})

MOCK_USERS = pd.DataFrame({
    "user_name": ["alice", "bob"],
    "query_count": [100, 50],
    "total_execution_ms": [50000, 20000],
    "credits_estimate": [2.0, 1.0],
})

MOCK_STORAGE = pd.DataFrame({
    "usage_month": ["2026-04-01", "2026-05-01"],
    "database_name": ["DB_PROD", "DB_PROD"],
    "average_database_bytes": [1e12, 1.3e12],
    "average_database_tb": [1e12 / 1024**4, 1.3e12 / 1024**4],
})


@patch("app.services.costs.query_to_df", return_value=MOCK_METERING)
def test_get_warehouse_costs_returns_dataframe(mock_query):
    df = get_warehouse_costs(days=30)
    assert isinstance(df, pd.DataFrame)
    assert "cost_usd" in df.columns
    assert len(df) == 2


@patch("app.services.costs.query_to_df", return_value=MOCK_USERS)
def test_get_top_users_returns_dataframe(mock_query):
    df = get_top_users(days=30)
    assert isinstance(df, pd.DataFrame)
    assert "user_name" in df.columns


@patch("app.services.costs.query_to_df", return_value=MOCK_STORAGE)
def test_get_storage_trends_returns_dataframe(mock_query):
    df = get_storage_trends(months=6)
    assert isinstance(df, pd.DataFrame)
    assert "average_database_tb" in df.columns
