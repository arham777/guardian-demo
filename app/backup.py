import subprocess


def archive(folder: str) -> subprocess.CompletedProcess:
    return subprocess.run(f"tar -czf backup.tgz {folder}", shell=True, check=False)
