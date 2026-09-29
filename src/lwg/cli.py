import argparse

from .auth import setup_credentials
from .git import run_git


def init_repo(url):
    try:
        print("Initializing repository...")
        run_git("init")

        print("Adding files...")
        run_git("add", ".")

        print("Creating initial commit...")
        run_git("commit", "-m", "Initial commit")

        print("Setting branch to main...")
        run_git("branch", "-M", "main")

        print("Adding remote...")
        run_git("remote", "add", "origin", url)

        print("Pushing to GitHub...")
        run_git("push", "-u", "origin", "main")

        print("\n✓ Repository initialized successfully.")

    except RuntimeError as error:
        print(f"\n✗ Error:\n{error}")


def push(message, branch):
    try:
        print("Adding files...")
        run_git("add", ".")

        print("Creating commit...")
        run_git("commit", "-m", message)

        print(f"Pushing to {branch}...")
        run_git("push", "origin", branch)

        print("\n✓ Push successful.")

    except RuntimeError as error:
        print(f"\n✗ Error:\n{error}")


def main():
    parser = argparse.ArgumentParser(
        prog="lwg",
        description="LWG - Light Weight Git"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="LWG 0.1.0"
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    # lwg setup
    subparsers.add_parser(
        "setup",
        help="Set up GitHub HTTPS credentials"
    )

    # lwg i <url>
    init_parser = subparsers.add_parser(
        "i",
        help="Initialize and connect a repository"
    )

    init_parser.add_argument(
        "url",
        help="GitHub repository URL"
    )

    # lwg p "message" main
    push_parser = subparsers.add_parser(
        "p",
        help="Add, commit and push changes"
    )

    push_parser.add_argument(
        "message",
        help="Commit message"
    )

    push_parser.add_argument(
        "branch",
        help="Branch to push to"
    )

    args = parser.parse_args()

    if args.command == "setup":
        setup_credentials()

    elif args.command == "i":
        init_repo(args.url)

    elif args.command == "p":
        push(args.message, args.branch)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()