import os

def database_password() -> str:
    """Return the database password from the environment variable DB_PASSWORD.

    Raises:
        RuntimeError: If the environment variable is not set.
    """
    pwd = os.getenv("DB_PASSWORD")
    if pwd is None:
        raise RuntimeError("Database password not set in environment")
    return pwd
