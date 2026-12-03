import subprocess


def archive(folder: str) -> subprocess.CompletedProcess:
    # Use a list of arguments and avoid invoking a shell to prevent command injection.
    return subprocess.run(["tar", "-czf", "backup.tgz", folder], check=False)
