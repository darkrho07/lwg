import shutil
import subprocess


def find_git():
    git = shutil.which("git")

    if git is None:
        raise RuntimeError(
            "Git was not found.\n"
            "Please install Git and make sure it is available in PATH."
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

        if not error:
            error = "Git command failed."

        raise RuntimeError(error)

    return result.stdout.strip()