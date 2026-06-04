from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    snowflake_account: str
    snowflake_user: str
    snowflake_password: str
    snowflake_warehouse: str
    snowflake_database: str = "SNOWFLAKE"
    snowflake_schema: str = "ACCOUNT_USAGE"
    snowflake_role: str = "ACCOUNTADMIN"

    snowflake_credit_price: float = 3.00

    api_base_url: str = "http://localhost:8000"
    cache_ttl_seconds: int = 300

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
