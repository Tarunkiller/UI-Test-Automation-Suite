# Production-Grade UI Test Automation Framework

A scalable, production-grade UI Test Automation Framework designed using Python, Selenium WebDriver, Pytest, and Page Object Model (POM). This framework provides robust cross-browser test automation with industry-standard patterns such as explicit waits, JS fallbacks, parameterized execution, customized logging, and GitHub Actions CI/CD integration.

---

## 📂 Project Structure

```text
UI Test Automation Suite/
├── .github/
│   └── workflows/
│       └── ui_tests.yml       # GitHub Actions CI/CD Workflow
├── config/
│   └── config.json            # Base URL, browser type, environment, and wait settings
├── locators/
│   └── locators.py            # Complete extraction of UI locators via Selenium By
├── logs/
│   └── automation.log         # Auto-generated execution log file
├── pages/
│   ├── base_page.py           # High-level wrapper over base actions (Waits, JS Clicks, Screenshots)
│   ├── login_page.py          # Page Object for SauceDemo Login Page
│   ├── inventory_page.py      # Page Object for SauceDemo Inventory Catalog
│   ├── checkout_page.py       # Page Object for SauceDemo Checkout flow
│   └── search_page.py         # Page Object for Wikipedia search engine validation
├── reports/
│   ├── report.html            # Pytest execution HTML report
│   └── screenshots/           # Screenshots captured automatically on test failure
├── test_data/
│   └── test_data.py           # Centralized valid/invalid test parameters
├── tests/
│   ├── conftest.py            # Fixtures setup/teardown & screenshot hooks
│   ├── test_form.py           # Form validation tests
│   ├── test_login.py          # Authentication tests
│   ├── test_navigation.py     # Sorting, catalog, and cart badge tests
│   └── test_search.py         # Wikipedia query tests
├── pytest.ini                 # Pytest default config, markers, retry/rerun mechanisms
├── requirements.txt           # Main framework dependencies
└── README.md                  # Complete documentation with instructions
```

---

## 🛠️ Tech Stack & Features

* **Core**: Python 3.13+, Selenium WebDriver 4
* **Test Runner**: Pytest 7.4.0+
* **Design Pattern**: Page Object Model (POM)
* **Reporting**: `pytest-html` (Generates styled self-contained HTML test execution summaries)
* **Resilience Mechanisms**: Automatic failure screenshots (`conftest.py`), explicit waits, JS-based fallback interactions, and `pytest-rerunfailures` retries.
* **Continuous Integration**: GitHub Actions configuration running headless Chrome on pushes/pull requests.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- Google Chrome or Microsoft Edge browser installed

### 2. Installation
1. Clone the repository or navigate to the workspace directory.
2. Install dependencies using pip:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🏃 Running Tests

### Execute the Entire Suite
To run all test cases and generate a styled HTML report, execute:
```bash
python -m pytest -v
```

### Advanced Test Execution via CLI Arguments
Our test framework supports dynamic options passed via pytest CLI:
```bash
# Run tests using a specific browser (chrome or edge)
python -m pytest -v --browser edge

# Disable headless execution for debugging/visual tracking
python -m pytest -v --headless false

# Filter test execution by markers (e.g. only smoke or only regression tests)
python -m pytest -v -m smoke
python -m pytest -v -m regression
```

---

## 📊 Logging & Reporting

### Logging Configuration
Logs are automatically written to:
- `logs/automation.log`
- Console output (stdout) during manual terminal runs.

### HTML Test Reports
Every execution creates a beautiful self-contained HTML report located in:
`reports/report.html`

### Screenshots on Failures
Whenever a test case fails, Pytest hooks automatically capture a screenshot of the state of the application. Screenshots are saved to:
`reports/screenshots/`

---

## 🤖 CI/CD Workflow
The framework contains a GitHub Actions workflow defined in `.github/workflows/ui_tests.yml`. This workflow:
1. Triggers automatically on every push and pull request to the `main` and `master` branches.
2. Spins up a headless Ubuntu agent, sets up Python 3.10, and installs all dependencies.
3. Executes the full Pytest test suite in headless mode.
4. Uploads both the HTML test report and all collected execution logs as an artifact.
