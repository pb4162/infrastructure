import os
import json
import subprocess

def get_changed_files():
    PIPELINE_FILES = os.getenv("CI_PIPELINE_FILES")
    if PIPELINE_FILES is not None:
        print("Getting changed files for pipeline")
        changed_files = json.loads(PIPELINE_FILES)
    else:
        print("Getting changed files for pipeline with >500 files touched")
        raise NotImplementedError("TODO: Get list of changed files when >500 files changed")
        # BEFORE_PUSH_COMMIT = os.getenv("CI_PREV_COMMIT_SHA")
        # AFTER_PUSH_COMMIT = os.getenv("CI_COMMIT_SHA")
        # diff_command = ["git", "diff", "--name-only", BEFORE_PUSH_COMMIT, AFTER_PUSH_COMMIT]
        # changed_files = subprocess.check_output(diff_command, text=True).split()
    return changed_files

def configure_git():
    with open(".github_token") as f:
        github_token = f.read()
    CI_REPO = os.getenv("CI_REPO")
    subprocess.run(["git", "config", "user.name", "pb4162-bot[bot]"], check=True)
    subprocess.run(["git", "config", "user.email", "ci@pb4162.dev"], check=True)
    subprocess.run(["git", "remote", "set-url", "origin", f"https://x-access-token:{github_token}@github.com/{CI_REPO}.git"], check=True)
