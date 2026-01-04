import os

def create_project_on_disk(project_name: str, structure: list, code_map: dict):
    """
    Create folders and files on disk based on approved structure and code.
    """

    # Create folders first
    for item in structure:
        path = item.rstrip("/")

        if "." not in os.path.basename(path):
            os.makedirs(path, exist_ok=True)

    # Create files
    for relative_path, content in code_map.items():
        full_path = os.path.join(project_name, relative_path)

        parent_dir = os.path.dirname(full_path)
        os.makedirs(parent_dir, exist_ok=True)

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

    return True
