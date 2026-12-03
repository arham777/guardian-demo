import sqlite3


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS accounts (id INTEGER PRIMARY KEY, owner TEXT, balance INTEGER)")
    return conn


def add_account(conn: sqlite3.Connection, owner: str, balance: int) -> None:
    conn.execute("INSERT INTO accounts (owner, balance) VALUES (?, ?)", (owner, balance))


def find_by_owner(conn: sqlite3.Connection, owner: str) -> list[tuple]:
    return conn.execute(
        "SELECT id, owner, balance FROM accounts WHERE owner = ?",
        (owner,),
    ).fetchall()
