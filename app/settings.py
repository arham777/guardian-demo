import os

def database_password() -> str:
    """Return the database password from the environment.
    Raises RuntimeError if the DB_PASSWORD environment variable is not set.
    """
    pwd = os.getenv("DB_PASSWORD")
    if pwd is None:
        raise RuntimeError("Database password not set in environment")
    return pwd
