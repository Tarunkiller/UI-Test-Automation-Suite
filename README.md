# Multi-Stack UI Test Automation Framework (Python & Java)

A production-grade UI Test Automation Suite supporting cross-browser automation in both Python and Java, built using best practices such as Page Object Model (POM), ThreadLocal instances, explicit waits, JS fallback interactions, and CI/CD integrations.

---

## 📂 Project Structure

```text
UI Test Automation Suite/
│
├── .github/
│   └── workflows/
│       └── ui_tests.yml       # GitHub Actions CI/CD Workflow
│
├── .gitignore                 # Excludes local caches, reports, and logs
├── pytest.ini                 # Pytest configurations, markers, and retry mechanisms
├── requirements.txt           # Python framework dependencies
├── README.md                  # Comprehensive project documentation
│
├── config/                    # [Python] Base URLs, browser types, environment configurations
│   └── config.json
│
├── locators/                  # [Python] UI locators using Selenium By
│   └── locators.py
│
├── logs/                      # [Python] Auto-generated framework logs
│   └── automation.log
│
├── pages/                     # [Python] Reusable action wrappers & Page Object definitions
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── checkout_page.py
│   └── search_page.py
│
├── reports/                   # [Python] Pytest HTML test reporting and failure screenshots
│   ├── report.html
│   └── screenshots/
│
├── test_data/                 # [Python] Reusable credentials and test values
│   └── test_data.py
│
├── tests/                     # [Python] Pytest test execution suites
│   ├── conftest.py
│   ├── test_form.py
│   ├── test_login.py
│   ├── test_navigation.py
│   └── test_search.py
│
├── utils/                     # [Python] Logging and Driver Factory setups
│   ├── driver_factory.py
│   └── logger.py
│
└── java_framework/            # [Java] Independent Java Maven & TestNG Automation Framework
    ├── pom.xml                # Maven project specifications and dependencies
    ├── testng.xml             # Suite runner and thread control
    └── src/
        ├── main/
        │   ├── java/
        │   │   ├── locators/
        │   │   │   └── Locators.java
        │   │   ├── pages/
        │   │   │   ├── BasePage.java
        │   │   │   ├── LoginPage.java
        │   │   │   ├── InventoryPage.java
        │   │   │   ├── CheckoutPage.java
        │   │   │   └── SearchPage.java
        │   │   └── utils/
        │   │       ├── ConfigReader.java
        │   │       └── DriverFactory.java
        │   └── resources/
        │       └── config.properties
        └── test/
            └── java/
                └── tests/
                    ├── BaseTest.java
                    ├── LoginTest.java
                    ├── FormTest.java
                    ├── NavigationTest.java
                    └── SearchTest.java
```

---

## 🐍 1. Python Framework Usage

### Prerequisites
- Python 3.10 or higher
- Google Chrome browser

### Installation
```bash
pip install -r requirements.txt
```

### Running the Test Suite
```bash
# Execute entire Python suite
python -m pytest -v

# Run on a specific browser (chrome or edge)
python -m pytest -v --browser edge

# Run without headless mode
python -m pytest -v --headless false
```

---

## ☕ 2. Java Framework Usage

### Prerequisites
- Java JDK 11 or 17+
- Apache Maven

### Execution Steps
```bash
# Navigate to Java project folder
cd java_framework

# Run the test execution suite via Maven
mvn test
```

---

## 📊 Logging & Reporting

- **Python Suite**: HTML reports generated at `reports/report.html` and failure screenshots in `reports/screenshots/`. Console and file logs generated in `logs/automation.log`.
- **Java Suite**: Reports generated in `java_framework/target/surefire-reports/`.

---

## 🤖 CI/CD Workflow
The shared GitHub Actions workflow `.github/workflows/ui_tests.yml` triggers automatically on pushes and PRs to `main` and `master`, verifying the full automation project suites.
