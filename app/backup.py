import subprocess


def archive(folder: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["tar", "-czf", "backup.tgz", folder],
        check=False,
    )
