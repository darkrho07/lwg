import argparse


def main():
    parser = argparse.ArgumentParser(
        prog="lwg",
        description="LWG - Lightweight Git"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="LWG 0.1.0"
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    subparsers.add_parser("init")
    subparsers.add_parser("status")
    subparsers.add_parser("log")

    push_parser = subparsers.add_parser("push")

    push_parser.add_argument(
        "message",
        help="Commit message"
    )

    args = parser.parse_args()

    if args.command == "init":
       from .git import run_git

       try:
           print("Initializing repository...")
           output = run_git("init")
           print(output)
       except RuntimeError as e:
           print(f"Error: {e}")
   
    elif args.command == "status":
        from .git import run_git

        try:
           output = run_git("status", "--short")
           print(output or "No changes.")
        except RuntimeError as e:
           print(f"Error: {e}")

    elif args.command == "log":
        print("Showing history...")

    elif args.command == "push":
       from .git import push

       try:
           print("Adding changes...")
           output = push(args.message)
           print(output)
           print("✓ Successfully pushed.")
       except RuntimeError as e:
           print(f"Error: {e}")
    else:
        parser.print_help()