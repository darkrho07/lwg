LWG — Light Weight Git

""PyPI" (https://img.shields.io/pypi/v/lwg-git)" (https://pypi.org/project/lwg-git/)
""Python" (https://img.shields.io/pypi/pyversions/lwg-git)" (https://pypi.org/project/lwg-git/)
""License" (https://img.shields.io/github/license/darkrho07/lwg)" (https://github.com/darkrho07/lwg/blob/main/LICENSE)

LWG (Light Weight Git) is a lightweight command-line tool that simplifies common Git workflows into short, easy-to-remember commands.

Instead of repeatedly typing multiple Git commands, LWG provides a simple interface for initializing repositories, committing changes, and pushing them to a remote repository.

Features

- Simple workflow: Perform common Git operations with fewer commands.
- Quick initialization: Initialize a repository and connect it to a remote.
- One-command push: Stage, commit, and push changes together.
- GitHub authentication: Configure HTTPS credentials using "lwg setup".
- Lightweight: A minimal Python-based command-line tool.
- Git-powered: Uses your existing Git installation to perform operations.

Requirements

Before installing LWG, make sure you have:

- Python 3.10 or newer
- Git installed and available in your system's PATH
- A GitHub account and a repository, if you intend to push to GitHub

Check your installed versions:

python --version
git --version

Installation

Install LWG from PyPI:

python -m pip install lwg-git

Verify the installation:

lwg --version

Display the available commands:

lwg --help

Quick Start

1. Configure GitHub credentials

If you use GitHub over HTTPS, configure your credentials:

lwg setup

LWG will ask for your GitHub username and Personal Access Token (PAT).

«Security note: GitHub does not accept your account password for Git HTTPS authentication. Use a Personal Access Token instead. LWG's current credential setup uses Git's "store" helper, which saves credentials locally in plaintext. Use it only on a device where you trust the local user accounts.»

You can skip this step if your Git authentication is already configured.

2. Initialize a repository

Navigate to your project directory:

cd my-project

Run:

lwg i https://github.com/USERNAME/REPOSITORY.git

Replace the URL with your own GitHub repository URL.

LWG runs the equivalent of:

git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin URL
git push -u origin main

Your local project will be initialized, connected to the remote repository, and pushed to GitHub.

3. Push changes

After making changes to your project, run:

lwg p "your commit message" main

For example:

lwg p "added authentication system" main

LWG runs the equivalent of:

git add .
git commit -m "added authentication system"
git push origin main

Replace "main" with the branch you want to push to.

Commands

Command| Description
"lwg --help"| Display available commands
"lwg --version"| Display the installed version
"lwg setup"| Configure GitHub HTTPS credentials
"lwg i <url>"| Initialize a repository and connect it to a remote
"lwg p <message> <branch>"| Stage, commit, and push changes

Command Reference

"lwg setup"

Configure GitHub HTTPS credentials.

lwg setup

You will be prompted for:

- GitHub username
- GitHub Personal Access Token

The credentials are configured through Git's credential system.

"lwg i <url>"

Initialize the current directory as a Git repository and connect it to a remote repository.

Syntax:

lwg i <repository-url>

Example:

lwg i https://github.com/username/my-project.git

This command:

1. Initializes a Git repository.
2. Stages the files in the current directory.
3. Creates an initial commit.
4. Renames the current branch to "main".
5. Adds the remote repository as "origin".
6. Pushes the "main" branch to the remote.

Important: Run this command from the project directory you want to publish. Make sure the remote repository exists and is ready to receive the initial push.

"lwg p <message> <branch>"

Stage changes, create a commit, and push it to the specified branch.

Syntax:

lwg p "<commit message>" <branch>

Example:

lwg p "fix login bug" main

This command:

1. Stages changes in the current directory.
2. Creates a commit using the supplied message.
3. Pushes the commit to the specified remote branch.

The command assumes that the current directory is inside an existing Git repository and that the remote is configured as "origin".

"lwg --help"

Display the command-line help:

lwg --help

"lwg --version"

Display the installed LWG version:

lwg --version

Typical Workflow

A typical workflow looks like this:

# Navigate to your project
cd my-project

# Configure authentication (first time only)
lwg setup

# Initialize and push the repository (first time only)
lwg i https://github.com/username/my-project.git

# Push changes whenever needed
lwg p "added a new feature" main

# Push another update
lwg p "fixed a bug" main

Why LWG?

A typical Git initialization workflow involves several commands:

git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin URL
git push -u origin main

With LWG, the same workflow can be started with:

lwg i URL

Similarly, instead of manually staging, committing, and pushing every update:

git add .
git commit -m "message"
git push origin main

You can use:

lwg p "message" main

LWG is designed for developers who want a shorter interface for these repetitive Git operations while retaining Git as the underlying version control system.

Development

To work on the source code, clone the repository:

git clone https://github.com/darkrho07/lwg.git
cd lwg

Install it in editable mode:

python -m pip install -e .

You can now run the local development version:

lwg --help

Contributing

Contributions, bug reports, and feature suggestions are welcome.

To contribute:

1. Fork the repository.
2. Create a branch for your changes.
3. Make your changes and test them.
4. Open a pull request.

For bug reports or feature requests, open an issue:

"GitHub Issues" (https://github.com/darkrho07/lwg/issues)

License

LWG is distributed under the "MIT License" (LICENSE).

Links

- PyPI: "lwg-git" (https://pypi.org/project/lwg-git/)
- GitHub Repository: "darkrho07/lwg" (https://github.com/darkrho07/lwg)
- Issues: "Report a bug or request a feature" (https://github.com/darkrho07/lwg/issues)

Author

Created and maintained by "darkrho07" (https://github.com/darkrho07).

If you find LWG useful, consider giving the repository a ⭐ on GitHub.