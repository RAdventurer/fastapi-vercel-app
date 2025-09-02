import os

class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "Branch API")
    ENV: str = os.getenv("ENV", "production")

settings = Settings()
