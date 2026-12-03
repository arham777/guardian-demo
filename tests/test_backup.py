import subprocess

from app import backup


def test_archive_runs_tar_on_the_folder(monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: calls.append((args, kwargs)))
    backup.archive("reports")
    args, _ = calls[0]
    assert "tar" in str(args[0]) and "reports" in str(args[0])


def test_archive_uses_list_and_no_shell(monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: calls.append((args, kwargs)))
    backup.archive("logs")
    args, kwargs = calls[0]
    # The command should be passed as a list, not a string.
    assert isinstance(args[0], list)
    # Shell should not be invoked.
    assert kwargs.get("shell", False) is False
    # Verify the arguments contain the expected command and folder.
    assert args[0][0] == "tar"
    assert "logs" in args[0]

