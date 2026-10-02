import shutil
import subprocess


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
        error = result.stderr.strip()

        if result.stdout.strip():
            error += f"\n{result.stdout.strip()}"

        raise RuntimeError(
            error or "Git command failed."
        )

    return result.stdout.strip()