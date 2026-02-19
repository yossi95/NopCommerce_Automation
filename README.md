# NopCommerce Automation Framework

Automated end-to-end testing suite for the NopCommerce demo store, built with **Python**, **Pytest**, and **Selenium WebDriver**. 

The project follows the **Page Object Model (POM)** design pattern to ensure scalability, maintainability, and clear separation between test logic and UI interactions.

---

## 📊 Test Reporting (Allure)
The framework integrates **Allure Reports** to provide detailed execution analytics. 

### Key Reporting Features:
* **Visual Dashboards:** High-level summary of test results and execution trends.
* **Automatic Screenshots:** Captured on every test failure for rapid debugging.
* **Detailed Execution Steps:** Logical breakdown of each test case using Allure steps.
* **Severity Levels:** Tests are categorized from 'Minor' to 'Blocker'.

![Allure Dashboard](assets/dashboard.png)
![Test Failure Example](assets/failure_report.png)

---

## 🛠 Tech Stack
* **Language:** Python 3.13
* **Test Runner:** Pytest
* **Browser Automation:** Selenium WebDriver / Undetected-Chromedriver
* **Architecture:** Page Object Model (POM)

---

## 📋 Core Test Scenarios
* **Authentication:** Registration, login, and session management (Logout verification).
* **Shopping Cart:** Search functionality, price updates, and product removal logic.
* **Localization:** Currency switching (USD/EUR) and price symbol validation.
* **Guest Checkout:** Full E2E billing and shipping estimation flow.

---

## 🚀 Execution

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yossi95/NopCommerce_Automation.git](https://github.com/yossi95/NopCommerce_Automation.git)