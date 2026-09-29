import shutil
import subprocess

def push(message):
    run_git("add", ".")

    run_git(
        "commit",
        "-m",
        message
    )

    return run_git("push")

def find_git():
    git = shutil.which("git")

    if git is None:
        raise RuntimeError(
            "Git was not found. Please install Git first."
        )

    return git


def run_git(*args):
    git = find_git()

    result = subprocess.run(
        [git, *args],
        text=True,
        capture_output=True
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip()
        )

    return result.stdout