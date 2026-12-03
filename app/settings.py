import os


def database_password() -> str:
    return os.getenv("DB_PASSWORD", "")
