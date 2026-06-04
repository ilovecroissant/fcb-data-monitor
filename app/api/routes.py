from fastapi import APIRouter, Query
from app.services import costs, recommendations as rec_engine

router = APIRouter(prefix="/api")


@router.get("/costs")
def get_costs(days: int = Query(30, ge=1, le=365), warehouse: str | None = None):
    df = costs.get_warehouse_costs(days=days)
    if warehouse:
        df = df[df["warehouse_name"] == warehouse]
    return df.to_dict(orient="records")


@router.get("/users")
def get_users(days: int = Query(30, ge=1, le=365), limit: int = Query(20, ge=1, le=100)):
    df = costs.get_top_users(days=days, limit=limit)
    return df.to_dict(orient="records")


@router.get("/storage")
def get_storage(months: int = Query(6, ge=1, le=24)):
    df = costs.get_storage_trends(months=months)
    return df.to_dict(orient="records")


@router.get("/recommendations")
def get_recommendations(days: int = Query(30, ge=1, le=365)):
    metering = costs.get_warehouse_costs(days=days)
    queries = costs.get_expensive_queries(days=7)
    storage = costs.get_storage_trends(months=6)
    recs = rec_engine.get_all_recommendations(metering, queries, storage)
    return [vars(r) for r in recs]
