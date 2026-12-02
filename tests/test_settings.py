from app.settings import database_password


def test_database_password_is_available(monkeypatch):
    monkeypatch.setenv("DB_PASSWORD", "from-the-environment")
    assert isinstance(database_password(), str) and database_password()
