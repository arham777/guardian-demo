import os

def database_password() -> str:
    """Return the database password from the environment.

    Raises:
        EnvironmentError: If the DB_PASSWORD environment variable is not set.
    """
    pwd = os.getenv("DB_PASSWORD")
    if pwd is None:
        raise EnvironmentError("DB_PASSWORD environment variable not set")
    return pwd
