def generate_project_structure(project_name: str):
    return [
        f"{project_name}/",
        f"{project_name}/pages/",
        f"{project_name}/pages/__init__.py",
        f"{project_name}/pages/base_page.py",
        f"{project_name}/pages/feature_page.py",
        f"{project_name}/tests/",
        f"{project_name}/tests/__init__.py",
        f"{project_name}/tests/test_feature.py",
        f"{project_name}/conftest.py",          # ✅ IMPORTANT
        f"{project_name}/pytest.ini",
        f"{project_name}/requirements.txt",
        f"{project_name}/README.md",
    ]
