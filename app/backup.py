import subprocess


def archive(folder: str) -> subprocess.CompletedProcess:
    # Use a list of arguments to avoid invoking a shell and prevent command injection
    return subprocess.run(["tar", "-czf", "backup.tgz", folder], check=False)
