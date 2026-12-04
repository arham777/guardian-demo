import subprocess

from app import backup


def test_archive_runs_tar_on_the_folder(monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: calls.append((args, kwargs)))
    backup.archive("reports")
    args, _ = calls[0]
    assert "tar" in args[0] and "reports" in args[0]
