import os


class Settings:
    MODE: str = os.getenv("MODE", "DEV")
    DB_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./data/app.db")
    API_KEY: str = os.getenv("API_KEY", "dev-key")
    APP_NAME: str = os.getenv("APP_NAME", "Organizations API")


settings = Settings()
