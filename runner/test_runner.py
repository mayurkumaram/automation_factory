import os
import subprocess

def run_pytest(project_path):
    """
    Run pytest and capture full stdout + stderr.
    """

    pytest_executable = (
        os.path.join(project_path, ".venv", "Scripts", "pytest.exe")
        if os.name == "nt"
        else os.path.join(project_path, ".venv", "bin", "pytest")
    )

    if not os.path.exists(pytest_executable):
        return False, f"ERROR: pytest not found at {pytest_executable}\n"

    command = [pytest_executable]

    result = subprocess.run(
        command,
        cwd=project_path,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    logs = ""
    logs += "COMMAND:\n" + " ".join(command) + "\n\n"
    logs += "STDOUT:\n" + (result.stdout or "NO STDOUT\n") + "\n"
    logs += "STDERR:\n" + (result.stderr or "NO STDERR\n") + "\n"
    logs += f"EXIT CODE: {result.returncode}\n"

    return result.returncode == 0, logs
