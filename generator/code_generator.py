import re


def make_safe_identifier(name: str) -> str:
    name = name.lower().strip()
    name = re.sub(r"\s+", "_", name)
    name = re.sub(r"[^a-z0-9_]", "", name)
    return name


# ================= BASE PAGE =================
def generate_base_page():
    return (
        "from playwright.sync_api import Page, TimeoutError\n\n"
        "class BasePage:\n"
        "    def __init__(self, page: Page):\n"
        "        self.page = page\n\n"
        "    def open(self, url: str):\n"
        "        self.page.goto(url, wait_until=\"domcontentloaded\")\n"
        "        self.wait_if_blocked()\n\n"
        "    def fill(self, selector: str, value: str):\n"
        "        self.wait_if_blocked()\n"
        "        self.page.wait_for_selector(selector, timeout=60000)\n"
        "        self.page.fill(selector, value)\n"
        "        self.page.press(selector, \"Enter\")\n"
        "        self.wait_if_blocked()\n\n"
        "    def click(self, selector: str):\n"
        "        self.wait_if_blocked()\n"
        "        self.page.wait_for_selector(selector, timeout=60000)\n"
        "        self.page.click(selector)\n"
        "        self.wait_if_blocked()\n\n"
        "    def wait_if_blocked(self, max_wait: int = 300):\n"
        "        blockers = [\n"
        "            \"text=I’m not a robot\",\n"
        "            \"text=I'm not a robot\",\n"
        "            \"text=Accept all\",\n"
        "            \"text=Accept cookies\",\n"
        "            \"text=Before you continue\",\n"
        "            \"iframe[src*='captcha']\",\n"
        "            \"iframe[src*='recaptcha']\",\n"
        "        ]\n\n"
        "        for _ in range(max_wait):\n"
        "            for selector in blockers:\n"
        "                try:\n"
        "                    if self.page.locator(selector).first.is_visible(timeout=500):\n"
        "                        print(\"⏸ BLOCKING SCREEN DETECTED — waiting for human action...\")\n"
        "                        self.page.wait_for_timeout(1000)\n"
        "                        break\n"
        "                except TimeoutError:\n"
        "                    pass\n"
        "            else:\n"
        "                return\n\n"
        "        print(\"⚠️ Manual wait timeout reached. Continuing...\")\n\n"
        "    def screenshot(self, name: str):\n"
        "        self.wait_if_blocked()\n"
        "        self.page.wait_for_load_state(\"networkidle\")\n"
        "        self.page.screenshot(path=name)\n"
    )


# ================= FEATURE PAGE =================
def generate_feature_page(steps):
    lines = [
        "from pages.base_page import BasePage",
        "",
        "class FeaturePage(BasePage):",
        "    def __init__(self, page):",
        "        super().__init__(page)",
        "",
    ]

    for step in steps:
        action = step.get("action")
        selector = step.get("selector", "")

        if action == "enter_search_text":
            selector = selector.replace('"', '\\"')
            lines.extend([
                "    def search(self, text):",
                f"        self.fill(\"{selector}\", text)",
                "",
            ])


        elif action == "wait_for_results":
            lines.extend([
                "    def wait_for_results(self):",
                "        self.page.wait_for_load_state('networkidle')",
                "",
            ])

        elif action == "wait_for_manual_action":
            lines.extend([
                "    def wait_for_manual_action(self):",
                "        self.wait_for_manual_action(60)",
                "",
            ])


    return "\n".join(lines)


# ================= TEST FILE =================
def generate_test_file(project_name, website_url, steps):
    safe = make_safe_identifier(project_name)

    lines = [
        "from pages.feature_page import FeaturePage",
        "",
        f"def test_{safe}(page):",
        "    feature = FeaturePage(page)",
        f"    feature.open('{website_url}')",
    ]

    for step in steps:
        action = step.get("action")

        if action == "enter_search_text":
            lines.append(f"    feature.search('{step['value']}')")
        elif action == "wait_for_results":
            lines.append("    feature.wait_for_results()")
        elif action == "take_screenshot":
            lines.append("    feature.screenshot('result.png')")
        elif action == "wait_for_manual_action":
            lines.append("    feature.wait_for_manual_action()")

    return "\n".join(lines)


# ================= CONFIG FILES =================
def generate_conftest():
    return (
        "import sys\n"
        "import os\n\n"
        "PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))\n"
        "if PROJECT_ROOT not in sys.path:\n"
        "    sys.path.insert(0, PROJECT_ROOT)\n"
    )


def generate_requirements():
    return "playwright\npytest\npytest-playwright\n"


def generate_pytest_ini():
    return "[pytest]\naddopts = -v --headed --slowmo=500\n"


def generate_readme(project_name, website_url, goal, steps):
    steps_md = "\n".join(
        [f"{i + 1}. {step['description']}" for i, step in enumerate(steps)]
    )

    return f"""# {project_name}

This project was **automatically generated** using **AutomationFactory** 🏭 —  
a Python-based automation project generator that creates, runs, tests, and publishes browser automation projects with minimal manual effort.

---

## 🚀 About AutomationFactory

**AutomationFactory** is a custom-built automation tool designed to:

- Convert plain English goals into automation steps
- Generate clean Playwright + Pytest project structures
- Auto-create Page Object Model code
- Install dependencies and run tests automatically
- Push validated projects directly to GitHub

---

## 🌐 Target Website
{website_url}

## 🎯 Automation Goal
{goal}

## 🧩 Automation Workflow
{steps_md}

📸 **Screenshot Output**  
A screenshot named `result.png` is generated locally after the results page loads.

---

## 🏗 Project Structure

```
{project_name}/
├── pages/
│   ├── base_page.py        # Common browser actions
│   └── feature_page.py    # YouTube-specific actions
├── tests/
│   └── test_feature.py    # Automated test scenario
├── conftest.py            # Pytest configuration
├── pytest.ini             # Playwright test settings
├── requirements.txt       # Python dependencies
├── .gitignore             # Ignore virtualenv & artifacts
└── README.md              # Project documentation
```

---

## 🧪 Tech Stack

- **Python**
- **Playwright**
- **Pytest**
- **Page Object Model (POM)**
- **AutomationFactory**

---

## ▶️ How to Run the Test

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Install Playwright browsers
```bash
playwright install
```

### 3️⃣ Run the automation test
```bash
pytest
```

---

## ✅ Test Behavior

- Browser runs in **headed mode** (visible)
- Slow motion is enabled for better observability
- Test waits for page stability before taking screenshots

---

## 📌 Why This Project Exists

This project demonstrates:

- Real-world browser automation
- Clean, maintainable test structure
- AutomationFactory’s ability to generate production-ready projects
- End-to-end automation from goal → code → execution → GitHub

---

## 🏭 Generated By

**AutomationFactory**  
> Generate, run, and publish automation projects automatically.

---

## 📄 License

This project is intended for learning, demonstration, and portfolio purposes.
"""


def generate_gitignore():
    return """__pycache__/
*.py[cod]
.venv/
venv/
env/
.pytest_cache/
pytest-cache-files-*/
playwright-report/
test-results/
.deps_installed
.DS_Store
Thumbs.db
.vscode/
.idea/
"""
