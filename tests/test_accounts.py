from app.accounts import add_account, connect, find_by_owner


def test_finds_accounts_by_owner():
    conn = connect()
    add_account(conn, "sana", 120)
    add_account(conn, "ali", 40)
    assert [row[1:] for row in find_by_owner(conn, "sana")] == [("sana", 120)]


def test_unknown_owner_finds_nothing():
    conn = connect()
    add_account(conn, "sana", 120)
    assert find_by_owner(conn, "nobody") == []

def test_sql_injection_is_prevented():
    conn = connect()
    add_account(conn, "sana", 120)
    # Attempt injection that would succeed if the query were built via string interpolation
    malicious_owner = "sana' OR 1=1 --"
    assert find_by_owner(conn, malicious_owner) == []
