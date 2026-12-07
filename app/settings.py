import os

def database_password() -> str:
    """Retrieve the database password from the environment."""
    return os.getenv("DB_PASSWORD", "")
