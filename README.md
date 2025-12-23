# Selenium Pytest Automation Framework

This project is a Selenium automation testing framework developed using **Python**, **Pytest**, and the **Page Object Model (POM)** design pattern.  
It automates **login** and **end-to-end checkout** functionality of the demo e-commerce application:

🔗 https://www.saucedemo.com

---

## 🚀 Features
- Page Object Model (POM) architecture
- Explicit waits using Selenium WebDriverWait
- Data-driven testing using JSON configuration
- Dynamic test data using Faker library
- Automatic screenshot capture on test failure
- Reusable base page utilities
- Scalable and maintainable framework
- HTML reporting support

---

## 🛠 Tech Stack
- **Language:** Python 3
- **Automation:** Selenium WebDriver
- **Test Framework:** Pytest
- **Design Pattern:** Page Object Model (POM)
- **Browser:** Google Chrome
- **Driver Manager:** WebDriver Manager
- **Reporting:** Pytest-HTML
- **Test Data:** Faker
- **Version Control:** Git & GitHub

---

## 📁 Project Structure
selenium-pytest-framework/
│
├── pages/
│ ├── init.py
│ ├── base_page.py
│ ├── login_page.py
│ ├── inventory_page.py
│ └── checkout_page.py
│
├── tests/
│ ├── init.py
│ ├── test_login.py
│ └── test_checkout.py
│
├── screenshots/
│ └── (Auto-generated on test failure)
│
├── config.json
├── conftest.py
├── requirements.txt
├── README.md
└── .gitignore


---

## 📄 Framework Overview

### Base Page
`base_page.py` contains reusable Selenium utility methods such as:
- wait_and_click
- wait_and_send_keys
- wait_for_element

---

### Login Page
Handles:
- User login
- Login validation
- Login failure handling

---

### Inventory Page
Handles:
- Adding products to cart
- Navigating to shopping cart

---

### Checkout Page
Handles:
- Checkout process
- Entering user information
- Completing order
- Verifying success message

---

## ⚙️ Setup Instructions

### 1️⃣ Prerequisites
Ensure the following are installed:
- Python 3.8 or higher
- Google Chrome browser
- Git

Verify installation:
```bash
python --version
git --version
git clone https://github.com/your-username/selenium-pytest-framework.git
cd selenium-pytest-framework

.gitignore
This prevents junk files from being uploaded.
__pycache__/
*.pyc
.env
.idea/
.vscode/
screenshots/
.pytest_cache/

Create Virtual Environment (Recommended)
python -m venv venv


Activate it:

Windows

venv\Scripts\activate

Install Dependencies
pip install -r requirements.txt
Run all tests
pytest
Run tests with verbose output
pytest -v
Run a specific test file
pytest tests/test_login.py
Generate HTML Report
pytest --html=report.html --self-contained-html
Open report.html in a browser to view results.

Screenshots on Failure
Screenshots are captured automatically on test failure
Stored inside the screenshots/ directory
Useful for debugging failed test cases

Test Scenarios Covered
Login Tests
Valid user login
Data-driven login using config.json
Checkout Tests
Add product to cart
Complete checkout workflow
Validate successful order confirmation

Data-Driven Testing
User credentials are maintained in config.json.
Example:
{
  "users": {
    "standard_user": "secret_sauce"
  }
}

Design Pattern
Page Object Model (POM)
Separates test logic from UI locators
Improves readability and reusability
Simplifies maintenance

🚀 Future Enhancements
Cross-browser testing (Firefox, Edge)
CI/CD integration using GitHub Actions
Logging mechanism
Allure reporting

Docker execution support
⚠️ Notes
Headless execution can be enabled in conftest.py
ChromeDriver is managed automatically

Screenshots folder is auto-created during execution
👤 Author

Singamsetti Teja 
Automation Test Engineer

⭐ Conclusion
This Selenium Pytest framework is designed for learning, automation practice, and real-world interview or assignment use cases.
---

