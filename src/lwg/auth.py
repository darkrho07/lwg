import getpass

from .git import find_git
import subprocess


def setup_credentials():
    print("LWG GitHub Setup")
    print("----------------")

    username = input("GitHub username: ").strip()

    if not username:
        print("✗ Username cannot be empty.")
        return

    token = getpass.getpass("GitHub personal access token: ").strip()

    if not token:
        print("✗ Token cannot be empty.")
        return

    git = find_git()

    credential_input = (
        "protocol=https\n"
        "host=github.com\n"
        f"username={username}\n"
        f"password={token}\n"
        "\n"
    )

    result = subprocess.run(
        [git, "credential", "approve"],
        input=credential_input,
        text=True,
        capture_output=True
    )

    if result.returncode != 0:
        print(
            "✗ Failed to save credentials.\n"
            + (result.stderr.strip() or "")
        )
        return

    print("\n✓ GitHub credentials saved successfully.")
    print("You should not be asked for them on every push.")