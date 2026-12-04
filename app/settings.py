import os


def database_password() -> str:
    """Return the database password from the environment variable ``DB_PASSWORD``."""
    return os.getenv("DB_PASSWORD", "")
