# Terminal, OS & Developer Environment 

## 1. Terminal Fundamentals & Linux Basics

### Definitions
* **Terminal (Terminal Emulator):** a text-based window that lets you control your computer and run programs by typing commands instead of clicking icons or menus.
* **Shell (Bash):** The command-line interpreter (`Bourne Again SHell`) that reads your typed commands, interprets them, and communicates with the Linux kernel to execute programs.
* **Kernel:** The core of the Linux operating system that manages hardware resources (CPU, memory, disk, network) and system calls.
* **Root (`/`):** The top-level directory of the entire Linux filesystem hierarchy. Everything branches out from `/`.
* **Home Directory (`~` or `/home/<username>`):** Your personal user directory where your files, configurations (`.bashrc`), and projects live.
* **Sudo (`SuperUser DO`):** A command prefix that allows a permitted user to execute a command with administrative (`root`) privileges.

### Essential Navigation & System Commands

| Command | Description | Ubuntu / Bash Example |
| :--- | :--- | :--- |
| `pwd` | **Print Working Directory:** Displays the full absolute path of your current folder. | `pwd` $\rightarrow$ `/home/user/projects` |
| `ls` | **List:** Lists files and directories in the current folder. | `ls` |
| `ls -la` | Lists **all** files (`-a`, including hidden `.files`) in **long** format (`-l`, showing permissions, owner, size, and date). | `ls -la` |
| `cd` | **Change Directory:** Moves you into another folder. | `cd /var/log` or `cd ..` (parent) or `cd ~` (home) |
| `clear` | Clears the terminal screen (`Ctrl + L` shortcut). | `clear` |
| `whoami` | Displays the username of the currently logged-in user. | `whoami` |
| `<cmd> --help` | Displays a quick summary of flags and usage for a command. | `grep --help` |
| `history` | Shows a numbered list of previously executed commands in Bash. | `history` or `!42` (re-runs command #42) |

---

## 2. File and Folder Operations

### Definitions
* **Absolute Path:** A path starting from the root directory `/` (e.g., `/home/user/app/main.py`).
* **Relative Path:** A path relative to your current working directory using `.` (current folder) or `..` (parent folder) (e.g., `./app/main.py`).
* **File Permissions (`rwx`):** Access controls for **Owner (u)**, **Group (g)**, and **Others (o)**:
  * `r` (4) = Read
  * `w` (2) = Write
  * `x` (1) = Execute
* **Pipes (`|`) & Redirection (`>`, `>>`):**
  * `|`: Sends the `stdout` of one command as `stdin` to the next command.
  * `>`: Redirects output into a file (overwrites existing content).
  * `>>`: Appends output to the end of a file.

### Core File & Folder Commands

| Command | Description | Ubuntu / Bash Example |
| :--- | :--- | :--- |
| `mkdir` | **Make Directory:** Creates a new folder (`-p` creates nested parent folders automatically). | `mkdir projects` <br> `mkdir -p backend/app/routes` |
| `touch` | Creates an empty file or updates the timestamp of an existing file. | `touch index.js .env` |
| `rm` | **Remove:** Permanently deletes files (does not move to Trash). | `rm old_notes.txt` |
| `rm -rf` | **Recursive (`-r`) Force (`-f`) Remove:** Deletes a folder and everything inside it without confirmation prompts. **Use with extreme caution.** | `rm -rf build/` |
| `cp` | **Copy:** Copies files (`-r` required for directories). | `cp .env.example .env` <br> `cp -r src/ backup_src/` |
| `mv` | **Move / Rename:** Moves files/folders to a new location or renames them in place. | `mv draft.md README.md` <br> `mv app.py src/` |
| `cat` | **Concatenate:** Prints the entire contents of a file to the terminal. | `cat requirements.txt` |
| `less` | Views large files one page at a time (scroll with arrows, `/` to search, `q` to quit). | `less /var/log/syslog` |
| `head` / `tail` | Shows the first (`head`) or last (`tail`) 10 lines of a file (`tail -f` streams live updates). | `tail -n 20 app.log` <br> `tail -f server.log` |
| `grep` | Searches for text patterns inside files or command outputs (`-i` case-insensitive, `-r` recursive). | `grep -rn "TODO" ./src` |
| `find` | Searches for files and directories matching a name or condition. | `find . -name "*.py"` |
| `chmod` | Changes file/script permissions. | `chmod +x deploy.sh` <br> `chmod 755 script.sh` |
| `chown` | Changes file ownership (`user:group`). | `sudo chown -R $USER:$USER /var/www/app` |

---

## 3. Process and Port Management

### Definitions
* **Process:** Any running instance of a program or command in memory.
* **PID (Process ID):** A unique numeric identifier assigned by the Linux kernel to every active process.
* **Signal:** A software interrupt sent to a process (e.g., `SIGTERM` (`15`) asks a process to shut down gracefully; `SIGKILL` (`9`) forces immediate termination by the kernel).
* **Port:** A numbered virtual communication endpoint (`0`–`65535`) used by network services (e.g., `80` for HTTP, `443` for HTTPS, `3000` or `8000` for local dev servers).
* **Daemon / Service:** A background process managed by `systemd` on Ubuntu (e.g., PostgreSQL, Docker, Nginx).

### Process & Port Commands

A **process** is an active program running on your computer, and a **port** is a numbered virtual gateway that directs network traffic to that program.

* **Process**: A running instance of a program with its own dedicated memory and resources.
* **Port**: A numbered communication endpoint (0–65535) that routes internet or network data to the right process.

---

## 4. Environment Variables and `PATH`

### Definitions
* **Environment Variable:** A dynamic `KEY=VALUE` pair stored in the shell session that configures behavior for running processes (e.g., `DATABASE_URL`, `API_KEY`, `NODE_ENV`).
* **`PATH`:** A special colon-separated (`:`) environment variable containing a list of directories Bash searches in order whenever you type a command (like `python3`, `git`, or `node

## Package Managers (`pip`, `npm`) & Git Version Control 

---

# 1. Package Managers (`pip`, `npm`)

 **Package Manager:** A tool that installs, updates, and removes software libraries and dependencies automatically.
* **`pip` (Pip Installs Packages):** Python's package manager for installing libraries from PyPI (`fastapi`, `requests`, `numpy`).
* **Virtual Environment (`venv`):** An isolated Python environment per project (typically `.venv/`) so project dependencies stay separated from Ubuntu's system Python.
* **`requirements.txt`:** A plain-text list of Python packages and exact versions used to reproduce an environment elsewhere.
* **`npm` (Node Package Manager):** JavaScript/Node.js package manager for installing dependencies, managing `package.json`, and running project scripts.
* **`package.json` & `node_modules`:** `package.json` records project metadata, scripts, and declared dependencies; `node_modules/` holds the installed package files locally.

### Ubuntu / Bash Commands

#### Python (`venv` & `pip`)
```bash
sudo apt update && sudo apt install -y python3-venv python3-pip   # Install venv & pip on Ubuntu (if missing)
python3 -m venv .venv                                             # Create a virtual environment named .venv
source .venv/bin/activate                                         # Activate .venv in Bash
python3 -m pip install --upgrade pip                                                                   # Install packages
pip install <package name>                              # Install a specific package version
pip list                                                          # List installed packages in the active environment
pip freeze > requirements.txt                                     # Export installed packages to requirements.txt
pip install -r requirements.txt                                   # Install dependencies from requirements.txt
deactivate                                                        # Exit the virtual environment
```

# Git Fundamentals and Version Control (Linux / Ubuntu / Bash)

**Goal:** Master version control workflows, branching, collaboration, and recovery techniques entirely from the Ubuntu/Bash terminal.

---

## 1. Core Definitions & Mental Model

* **Version Control System (VCS):** A system that records changes to a file or set of files over time so you can recall specific versions later, compare modifications, and collaborate safely without overwriting others' work.
* **Git:** A distributed version control system where every developer has a full local copy of the repository and its complete commit history.
* **Repository (`repo`):** A project directory tracked by Git. It contains your project files and a hidden `.git/` folder where Git stores all history, branches, and configuration.
  1. **Working Directory:** Your active project files on disk where you edit, create, or delete code.
  2. **Staging Area (`Index`):** A preparation zone (`git add`) where you group exact changes to include in your next snapshot.
  3. **Local Repository (`.git`):** The permanent database of saved snapshots (`git commit`) on your machine.
* **Commit:** An immutable snapshot of your staged changes at a specific point in time, identified by a unique SHA-1 hash (e.g., `a1b2c3d`) and a descriptive message.
* **Branch:** A lightweight, movable pointer to a specific commit (e.g., `main`, `feature/auth`) allowing isolated parallel development.
* **`HEAD`:** A special pointer indicating the exact commit or branch you currently have checked out in your working directory.
* **Remote (`origin`):** A version of your repository hosted on a server (such as GitHub, GitLab, or Bitbucket) used for syncing and team collaboration.
* **`.gitignore`:** A plain-text file listing file patterns (like `.env`, `.venv/`, `node_modules/`, `__pycache__/`) that Git should deliberately ignore.

---

## 2. Initial Setup & Configuration (Ubuntu / Bash)

Before creating commits on a fresh Ubuntu system, configure your identity and preferred defaults.

| Command | Description | Example |
| :--- | :--- | :--- |
| `sudo apt install -y git` | Installs Git on Ubuntu using `apt`. | `sudo apt update && sudo apt install -y git` |
| `git --version` | Verifies the installed Git version. | `git --version` |
| `git config --global user.name` | Sets the name attached to all your commits. | `git config --global user.name "Alex Dev"` |
| `git config --global user.email` | Sets the email attached to all your commits. | `git config --global user.email "alex@example.com"` |
| `git config --global init.defaultBranch` | Sets `main` as the default initial branch name. | `git config --global init.defaultBranch main` |
| `git config --list` | Displays all active Git configuration settings. | `git config --list` |

---

## 3. Starting & Inspecting a Repository

| Command | Description | Example |
| :--- | :--- | :--- |
| `git init` | Initializes a brand-new local Git repository in the current folder. | `git init` |
| `git clone <url>` | Downloads an existing remote repository and its full history locally. | `git clone https://github.com/user/project.git` |
| `git status` | Shows the current branch, staged files, unstaged edits, and untracked files. | `git status` |
| `git diff` | Shows line-by-line unstaged differences in your Working Directory. | `git diff` |
| `git diff --staged` | Shows line-by-line differences currently in the Staging Area. | `git diff --staged` |
| `git log` | Displays detailed commit history (press `q` to exit). | `git log` |


---

## 4. Staging & Committing Changes

| Command | Description | Example |
| :--- | :--- | :--- |
| `git add <file>` | Moves specific file changes from Working Directory to Staging Area. | `git add app/main.py` |
| `git add .` | Stages all new, modified, and deleted files in the current directory. | `git add .` |
| `git commit -m "message"` | Saves staged changes to the local repository with a descriptive message. | `git commit -m "Add user authentication route"` |
| `git commit -am "message"` | Stages all **already-tracked** modified files and commits them in one step. | `git commit -am "Fix typo in config parser"` |
| `git commit --amend` | Modifies the most recent commit message or adds forgotten staged changes to it. | `git commit --amend -m "Updated commit message"` |

---

## 5. Branching & Merging

Branches let you build features or fix bugs safely without destabilizing `main`.

| Command | Description | Example |
| :--- | :--- | :--- |
| `git branch` | Lists all local branches (`*` marks your current branch). | `git branch` |
| `git branch -a` | Lists both local and remote-tracking branches. | `git branch -a` |
| `git switch -c <branch>` | Creates a new branch and switches to it immediately. | `git switch -c feat/payment-webhook` |
| `git switch <branch>` | Switches to an existing branch. | `git switch main` |
| `git merge <branch>` | Merges changes from `<branch>` into your currently active branch. | `git merge feat/payment-webhook` |
| `git branch -d <branch>` | Deletes a local branch after it has been safely merged (`-D` forces deletion). | `git branch -d feat/payment-webhook` |

---

## 6. Syncing with Remote Repositories (GitHub / GitLab)

| Command | Description | Example |
| :--- | :--- | :--- |
| `git remote -v` | Lists configured remote repository URLs (`fetch` and `push`). | `git remote -v` |
| `git remote add origin <url>` | Connects a local `git init` repository to a remote repository. | `git remote add origin https://github.com/user/repo.git` |
| `git push -u origin <branch>` | Pushes local commits to remote and sets upstream tracking (`-u`). | `git push -u origin main` |
| `git push` | Pushes new local commits to the tracked remote branch. | `git push` |
| `git fetch` | Downloads latest remote commits/branches without modifying local files. | `git fetch origin` |
| `git pull` | Fetches remote changes and immediately merges them into your current branch. | `git pull origin main` |

---

## 7. Stashing, Undoing & Recovery

| Command | Description | Example |
| :--- | :--- | :--- |
| `git stash` | Temporarily shelves uncommitted changes so you have a clean working directory. | `git stash` |
| `git stash pop` | Restores the most recently stashed changes and removes them from the stash list. | `git stash pop` |
| `git restore <file>` | Discards unstaged changes in a working directory file (reverts to last commit). | `git restore app/main.py` |
| `git restore --staged <file>` | Unstages a file from the Staging Area while keeping your edits on disk. | `git restore --staged .env` |
| `git revert <commit-hash>` | Safely undoes a past commit by creating a **new** inverse commit (safe for shared branches). | `git revert a1b2c3d` |
| `git reset --soft HEAD~1` | Undoes the last commit but keeps all changes staged. | `git reset --soft HEAD~1` |
| `git reset --hard HEAD~1` | Permanently discards the last commit and all uncommitted changes (**use carefully**). | `git reset --hard HEAD~1` |

---

## 8. Common End-to-End Bash Workflow

```bash
# 1. Start from an up-to-date main branch
git switch main
git pull origin main

# 2. Create a dedicated feature branch
git switch -c feat/search-endpoint

# 3. Make edits, inspect, stage, and commit
git status
git diff
git add .
git commit -m "Implement search endpoint with pagination"

# 4. Push your feature branch to GitHub to open a Pull Request
git push -u origin feat/search-endpoint
