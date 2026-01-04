import os
import subprocess
import sys

MARKER_FILE = ".deps_installed"


def run(cmd, cwd):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    log = (
        f"COMMAND:\n{' '.join(cmd)}\n\n"
        f"STDOUT:\n{result.stdout or 'NO STDOUT'}\n\n"
        f"STDERR:\n{result.stderr or 'NO STDERR'}\n\n"
        f"EXIT CODE: {result.returncode}\n\n"
    )
    return result.returncode == 0, log


def setup_virtualenv(path):
    venv_path = os.path.join(path, ".venv")
    if os.path.exists(venv_path):
        return True, "Virtualenv already exists. Skipping creation.\n\n"
    return run([sys.executable, "-m", "venv", ".venv"], path)


def install_dependencies(path):
    marker = os.path.join(path, MARKER_FILE)
    if os.path.exists(marker):
        return True, "Dependencies already installed. Skipping.\n\n"

    pip = os.path.join(path, ".venv", "Scripts", "pip.exe")
    ok, log = run([pip, "install", "-r", "requirements.txt"], path)

    if ok:
        with open(marker, "w") as f:
            f.write("installed")

    return ok, log


def install_playwright_browsers(path):
    pw = os.path.join(path, ".venv", "Scripts", "playwright.exe")
    return run([pw, "install"], path)
