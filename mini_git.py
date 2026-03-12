
import os
import sys
import hashlib
import shutil
from datetime import datetime

GIT_DIR = ".mini_git"
COMMITS_DIR = os.path.join(GIT_DIR, "commits")
INDEX_FILE = os.path.join(GIT_DIR, "index")
LOG_FILE = os.path.join(GIT_DIR, "log")


def init():
    os.makedirs(COMMITS_DIR, exist_ok=True)
    open(INDEX_FILE, "w").close()
    open(LOG_FILE, "w").close()
    print("Initialized empty mini git repository")


def add(filename):
    if not os.path.exists(filename):
        print("File not found")
        return

    with open(INDEX_FILE, "a") as f:
        f.write(filename + "\n")

    print(f"{filename} added to staging")


def commit(message):
    if not os.path.exists(INDEX_FILE):
        print("Run init first")
        return

    with open(INDEX_FILE) as f:
        files = f.read().splitlines()

    if not files:
        print("Nothing to commit")
        return

    commit_id = hashlib.sha1(str(datetime.now()).encode()).hexdigest()[:8]
    commit_path = os.path.join(COMMITS_DIR, commit_id)
    os.makedirs(commit_path)

    for file in files:
        if os.path.exists(file):
            shutil.copy(file, commit_path)

    with open(LOG_FILE, "a") as log:
        log.write(f"{commit_id} - {message}\n")

    open(INDEX_FILE, "w").close()

    print(f"Committed as {commit_id}")


def log():
    if not os.path.exists(LOG_FILE):
        print("No commits yet")
        return

    with open(LOG_FILE) as f:
        print(f.read())


def main():
    if len(sys.argv) < 2:
        print("Usage: python mini_git.py [init|add|commit|log]")
        return

    command = sys.argv[1]

    if command == "init":
        init()

    elif command == "add":
        if len(sys.argv) < 3:
            print("Specify file")
            return
        add(sys.argv[2])

    elif command == "commit":
        if len(sys.argv) < 3:
            print("Specify commit message")
            return
        message = sys.argv[2]
        commit(message)

    elif command == "log":
        log()

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
