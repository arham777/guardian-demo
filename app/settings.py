import os

def database_password() -> str:
    """Return the database password from the DB_PASSWORD environment variable."""
    return os.getenv("DB_PASSWORD", "")
