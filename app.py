import os
import streamlit as st

from generator.code_generator import generate_conftest

from brain.step_parser import parse_goal_to_steps, normalize_url
from brain.selector_engine import attach_selectors

from runner.github_manager import push_to_github

from generator.structure import generate_project_structure
from generator.code_generator import (
    generate_base_page,
    generate_feature_page,
    generate_test_file,
    generate_requirements,
    generate_pytest_ini,
    generate_readme,
    generate_gitignore    # ✅ ADD THIS
)
from generator.project_builder import create_project_on_disk

from runner.dependency_manager import (
    setup_virtualenv,
    install_dependencies,
    install_playwright_browsers
)
from runner.test_runner import run_pytest

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AutomationFactory",
    page_icon="🏭",
    layout="wide"
)

# ---------------- BRANDING ----------------
st.markdown(
    """
    <h1 style="margin-bottom:0;">🏭 AutomationFactory</h1>
    <p style="font-size:18px; color: gray; margin-top:0;">
        Generate, run, and publish automation projects automatically.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- SESSION STATE INIT ----------------
defaults = {
    "steps": [],
    "structure": [],
    "code": {},
    "generated": False,
    "project_path": "",
    "logs": "",
    "tests_passed": False,
    "github_logs": "",
    "github_pushed": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- INPUT SECTION ----------------
st.subheader("🔹 Project Input")

col1, col2 = st.columns(2)

with col1:
    project_name = st.text_input(
        "Project Name",
        placeholder="e.g. youtube_search_test"
    )
    website_url = st.text_input(
        "Website URL",
        placeholder="https://www.youtube.com"
    )

with col2:
    goal = st.text_area(
        "Automation Goal",
        placeholder="Open the website, search for atif aslam music, take screenshot",
        height=150
    )

analyze = st.button("🔍 Analyze Goal")

st.divider()

# ---------------- ANALYZE GOAL ----------------
if analyze:
    if not project_name or not website_url or not goal:
        st.error("Please fill all input fields.")
    else:
        normalized_url = normalize_url(website_url)
        steps = parse_goal_to_steps(goal, normalized_url)
        steps = attach_selectors(steps)

        st.session_state.steps = steps
        st.session_state.structure = generate_project_structure(project_name)

        st.session_state.code = {
    "pages/base_page.py": generate_base_page(),
    "pages/feature_page.py": generate_feature_page(steps),
    "tests/test_feature.py": generate_test_file(
        project_name, normalized_url, steps
    ),
    "conftest.py": generate_conftest(),
    "requirements.txt": generate_requirements(),
    "pytest.ini": generate_pytest_ini(),
    "README.md": generate_readme(
        project_name, normalized_url, goal, steps
    ),
    ".gitignore": generate_gitignore(),   # ✅ THIS IS THE KEY
}

        st.session_state.generated = False
        st.session_state.tests_passed = False
        st.session_state.logs = ""
        st.session_state.project_path = ""
        st.session_state.github_pushed = False
        st.session_state.github_logs = ""

        st.success("Goal analyzed successfully. Review everything below.")

# ---------------- STEP REVIEW ----------------
if st.session_state.steps:
    st.subheader("✏️ Review & Edit Automation Steps")

    for idx, step in enumerate(st.session_state.steps):
        with st.container():
            st.markdown(f"### Step {step['step']}")
            st.text(f"Action: {step['action']}")

            step["description"] = st.text_input(
                "Step Description",
                value=step["description"],
                key=f"desc_{idx}"
            )

            step["selector"] = st.text_input(
                "CSS Selector",
                value=step["selector"],
                key=f"selector_{idx}"
            )

            st.divider()

# ---------------- STRUCTURE PREVIEW ----------------
if st.session_state.structure:
    st.subheader("📁 Project Folder Structure Preview")
    for item in st.session_state.structure:
        st.code(item, language="text")

# ---------------- CODE PREVIEW ----------------
if st.session_state.code:
    st.subheader("📄 Generated Code Preview")
    for filename, code in st.session_state.code.items():
        with st.expander(filename):
            st.code(code, language="python")

# ---------------- APPROVE & GENERATE ----------------
if st.session_state.code and not st.session_state.generated:
    st.divider()
    st.subheader("✅ Final Approval")

    if st.button("🚀 Approve & Generate Project on Disk"):
        project_path = os.path.join(os.getcwd(), project_name)

        create_project_on_disk(
            project_name=project_name,
            structure=st.session_state.structure,
            code_map=st.session_state.code
        )

        st.session_state.project_path = project_path
        st.session_state.generated = True

        st.success(f"Project created at:\n{project_path}")

# ---------------- STEP 8: INSTALL & RUN ----------------
if st.session_state.generated:
    st.divider()
    st.subheader("⚙️ Environment Setup & Test Execution")

    project_path = st.session_state.project_path

    if st.button("🧪 Install Dependencies & Run Tests"):
        st.session_state.logs = ""
        st.session_state.tests_passed = False

        for fn in [
            setup_virtualenv,
            install_dependencies,
            install_playwright_browsers,
        ]:
            ok, output = fn(project_path)
            st.session_state.logs += output
            if not ok:
                st.error("❌ Setup failed. See logs.")
                break
        else:
            ok, output = run_pytest(project_path)
            st.session_state.logs += output

            if ok:
                st.session_state.tests_passed = True
                st.success("🎉 All tests passed successfully!")
            else:
                st.error("❌ Tests failed.")

# ---------------- COLLAPSIBLE LOGS ----------------
if st.session_state.logs:
    with st.expander("📜 View Execution Logs"):
        st.code(st.session_state.logs, language="bash")

# ---------------- FINAL STATUS ----------------
if st.session_state.tests_passed:
    st.success("Project is validated and ready for GitHub upload.")

# ---------------- STEP 9 — GITHUB PUSH ----------------
if st.session_state.tests_passed and not st.session_state.github_pushed:
    st.divider()
    st.subheader("🚀 STEP 9 — Publish to GitHub")

    push_choice = st.radio(
        "Do you want to push this project to GitHub?",
        options=["No", "Yes"],
        horizontal=True
    )

    if push_choice == "Yes":
        repo_name = st.text_input(
            "GitHub Repository Name",
            value=project_name
        )

        if st.button("📤 Push to GitHub"):
            ok, logs = push_to_github(
                st.session_state.project_path,
                repo_name
            )

            st.session_state.github_logs = logs

            if ok:
                st.session_state.github_pushed = True
                st.success(f"✅ Project pushed to GitHub as `{repo_name}`")
            else:
                st.error("❌ GitHub push failed.")

if st.session_state.github_logs:
    with st.expander("📜 GitHub Push Logs"):
        st.code(st.session_state.github_logs, language="bash")
