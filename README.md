# 🏭 AutomationFactory

> **Generate, run, and publish automation projects automatically.**

AutomationFactory is a Python-based platform that transforms **high-level automation goals** into **fully runnable browser automation projects** — complete with project structure, Playwright tests, dependency management, visible execution, and optional GitHub publishing.

This is not a script generator.  
It’s an **automation factory**.

---

## ✨ What AutomationFactory Does

AutomationFactory automates the *entire lifecycle* of an automation project:

1. 🧠 **Understands your goal**  
   Example:  
   > *“Open YouTube, search for Atif Aslam music, and take a screenshot”*

2. 🧩 **Breaks it into steps**
   - Open website  
   - Locate search box  
   - Enter search text  
   - Submit search  
   - Take screenshot  

3. 🏗️ **Generates a complete project**
   - Page Object Model structure  
   - Playwright + Pytest tests  
   - Config files  
   - README  
   - Virtual environment support  

4. ▶️ **Runs the automation**
   - Installs dependencies (only once)  
   - Launches a **visible browser** (headed mode)  
   - Executes tests with slow motion  

5. 🚀 **Publishes to GitHub (optional)**
   - Asks for user approval  
   - Creates repository  
   - Commits & pushes automatically  

---

## 🖥️ UI Highlights

- Clean Streamlit UI  
- Editable automation steps & selectors  
- Folder structure preview  
- Code preview before generation  
- Collapsible execution logs  
- Optional GitHub push after tests pass  

Everything happens **inside the UI** — no copy-paste chaos.

---

## 🧠 Key Design Principles

- ✅ Pure Python (no AI APIs)
- ✅ Deterministic & explainable logic
- ✅ Generator-level fixes (no manual patching)
- ✅ Real browser automation (Playwright)
- ✅ Professional project structure
- ✅ User-controlled publishing

---

## 📁 Example Generated Project Structure

```
my_project/
├── pages/
│   ├── base_page.py
│   └── feature_page.py
│
├── tests/
│   └── test_feature.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

- Python  
- Playwright  
- Pytest  
- Pytest-Playwright  
- Streamlit  
- GitHub CLI (optional)  

---

## ▶️ How to Run AutomationFactory

```bash
git clone https://github.com/your-username/automationfactory.git
cd automationfactory
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 🚀 Optional: GitHub Publishing

AutomationFactory can publish generated projects to GitHub.

**Requirements:**
- Git installed
- GitHub CLI installed
- Logged in using:
```bash
gh auth login
```

---

## 🎯 Ideal For

- Automation Engineers  
- QA Engineers  
- Students building portfolios  
- Developers prototyping automation  
- Anyone tired of repetitive setup  

---

## 🧭 Roadmap

- Assertions engine  
- Cookie popup handling  
- Login flow support  
- GitHub Actions CI  
- CLI version  

---

## 🏭 About AutomationFactory

AutomationFactory is inspired by **internal developer platforms** used in real engineering teams.  
It focuses on **clarity, control, and automation at scale**.

---

✨ *Built with passion. Designed for real automation.*