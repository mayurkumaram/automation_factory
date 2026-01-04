import subprocess
import os


def run(cmd, cwd):
    result = subprocess.run(
        cmd,
        cwd=cwd,
        shell=True,
        capture_output=True,
        text=True
    )
    return result.returncode == 0, result.stdout + result.stderr


def push_to_github(project_path: str, repo_name: str):
    logs = ""

    # ---------------- INIT GIT ----------------
    ok, out = run("git init", project_path)
    logs += out
    if not ok:
        return False, logs

    # ---------------- SAFETY CLEANUP ----------------
    # Remove junk from git index if accidentally tracked
    cleanup_cmds = [
        "git rm -r --cached .venv 2>nul",
        "git rm -r --cached __pycache__ 2>nul",
        "git rm -r --cached .pytest_cache 2>nul",
    ]

    for cmd in cleanup_cmds:
        _, out = run(cmd, project_path)
        logs += out

    # ---------------- ADD & COMMIT ----------------
    ok, out = run("git add .", project_path)
    logs += out
    if not ok:
        return False, logs

    ok, out = run('git commit -m "Initial automation project"', project_path)
    logs += out
    if not ok:
        return False, logs

    # ---------------- CREATE REPO & PUSH ‘‘ ----------------
    ok, out = run(
        f"gh repo create {repo_name} --source . --public --push",
        project_path
    )
    logs += out

    return ok, logs
