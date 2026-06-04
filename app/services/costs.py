"""
Data layer: Snowflake cost and usage queries.
All functions return pandas DataFrames.
"""
import pandas as pd
from app.core.snowflake_client import query_to_df
from app.core.config import settings

CREDIT_PRICE = settings.snowflake_credit_price


def get_warehouse_costs(days: int = 30) -> pd.DataFrame:
    """
    Daily credit + dollar cost per warehouse for the last `days` days.
    Columns: warehouse_name, usage_date, credits_used, cost_usd
    """
    sql = f"""
        SELECT
            warehouse_name,
            DATE_TRUNC('day', start_time)::DATE AS usage_date,
            SUM(credits_used)                   AS credits_used,
            SUM(credits_used) * {CREDIT_PRICE}  AS cost_usd
        FROM SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY
        WHERE start_time >= DATEADD('day', -{days}, CURRENT_DATE)
        GROUP BY 1, 2
        ORDER BY 2 DESC, 3 DESC
    """
    return query_to_df(sql)


def get_top_users(days: int = 30, limit: int = 20) -> pd.DataFrame:
    """
    Top users by total credits consumed (via query execution time proxy).
    Columns: user_name, query_count, total_execution_ms, credits_estimate
    """
    sql = f"""
        SELECT
            user_name,
            COUNT(*)                                    AS query_count,
            SUM(execution_time)                         AS total_execution_ms,
            SUM(credits_used_cloud_services)            AS credits_estimate
        FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
        WHERE start_time >= DATEADD('day', -{days}, CURRENT_DATE)
          AND execution_status = 'SUCCESS'
        GROUP BY 1
        ORDER BY 4 DESC NULLS LAST
        LIMIT {limit}
    """
    return query_to_df(sql)


def get_storage_trends(months: int = 6) -> pd.DataFrame:
    """
    Monthly storage usage in TB.
    Columns: usage_month, database_name, average_database_bytes, average_database_tb
    """
    sql = f"""
        SELECT
            DATE_TRUNC('month', usage_date)::DATE       AS usage_month,
            database_name,
            AVG(average_database_bytes)                 AS average_database_bytes,
            AVG(average_database_bytes) / POWER(1024,4) AS average_database_tb
        FROM SNOWFLAKE.ACCOUNT_USAGE.DATABASE_STORAGE_USAGE_HISTORY
        WHERE usage_date >= DATEADD('month', -{months}, CURRENT_DATE)
        GROUP BY 1, 2
        ORDER BY 1 DESC, 3 DESC
    """
    return query_to_df(sql)


def get_expensive_queries(days: int = 7, limit: int = 50) -> pd.DataFrame:
    """
    Most expensive individual queries by bytes scanned.
    Columns: query_id, user_name, warehouse_name, bytes_scanned, execution_time, query_text
    """
    sql = f"""
        SELECT
            query_id,
            user_name,
            warehouse_name,
            bytes_scanned,
            execution_time,
            LEFT(query_text, 200) AS query_text
        FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
        WHERE start_time >= DATEADD('day', -{days}, CURRENT_DATE)
          AND execution_status = 'SUCCESS'
        ORDER BY bytes_scanned DESC NULLS LAST
        LIMIT {limit}
    """
    return query_to_df(sql)
