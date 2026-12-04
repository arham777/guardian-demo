import os

def database_password() -> str:
    pwd = os.getenv("DB_PASSWORD")
    if pwd is None:
        raise RuntimeError("Database password not set in environment variable DB_PASSWORD")
    return pwd
