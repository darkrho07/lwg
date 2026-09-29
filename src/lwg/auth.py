import getpass
import subprocess

from .git import find_git


def run_git_raw(git, *args, input_data=None):
    return subprocess.run(
        [git, *args],
        input=input_data,
        text=True,
        capture_output=True
    )


def setup_credentials():
    git = find_git()

    print("LWG GitHub Setup")
    print("----------------")

    username = input("GitHub username: ").strip()

    if not username:
        print("✗ Username cannot be empty.")
        return

    token = getpass.getpass(
        "GitHub personal access token: "
    ).strip()

    if not token:
        print("✗ Token cannot be empty.")
        return

    # Store GitHub username in Git configuration.
    result = run_git_raw(
        git,
        "config",
        "--global",
        "credential.https://github.com.username",
        username
    )

    if result.returncode != 0:
        print(
            "✗ Could not save username.\n"
            + result.stderr.strip()
        )
        return

    # Tell Git to use its credential store.
    result = run_git_raw(
        git,
        "config",
        "--global",
        "credential.helper",
        "store"
    )

    if result.returncode != 0:
        print(
            "✗ Could not configure credential storage.\n"
            + result.stderr.strip()
        )
        return

    # Give the token to Git's credential system.
    credential_data = (
        "protocol=https\n"
        "host=github.com\n"
        f"username={username}\n"
        f"password={token}\n"
        "\n"
    )

    result = run_git_raw(
        git,
        "credential",
        "approve",
        input_data=credential_data
    )

    if result.returncode != 0:
        print(
            "✗ Could not save GitHub token.\n"
            + result.stderr.strip()
        )
        return

    print("\n✓ GitHub credentials configured.")
    print(f"✓ Username: {username}")
    print("✓ Token saved.")