import os


def database_password() -> str:
    """Return the database password from the environment.

    The password must be provided via the ``DB_PASSWORD`` environment variable.
    A clear ``RuntimeError`` is raised if the variable is missing, avoiding any
    hard‑coded secrets in the source code.
    """
    pwd = os.getenv("DB_PASSWORD")
    if pwd is None:
        raise RuntimeError("Database password not set in environment variable DB_PASSWORD")
    return pwd
