import subprocess

from app import backup


def test_archive_runs_tar_on_the_folder(monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda *args, **kwargs: calls.append((args, kwargs)))
    backup.archive("reports")
    args, _ = calls[0]
    assert "tar" in str(args[0]) and "reports" in str(args[0])

def test_archive_uses_list_arguments(monkeypatch):
    captured = {}
    def fake_run(*args, **kwargs):
        captured["args"] = args
        return subprocess.CompletedProcess(args=args, returncode=0)
    monkeypatch.setattr(subprocess, "run", fake_run)
    backup.archive("reports")
    assert isinstance(captured["args"][0], list)
