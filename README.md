# OrangeHRM Login & Logout - Selenium Automation Testing

## 🎯 Project Overview
Automated testing of OrangeHRM demo application covering
Login and Logout modules using Selenium WebDriver and Python pytest.
All 20 test cases passed successfully.

**Demo URL:** https://opensource-demo.orangehrmlive.com/

## 🛠️ Tools & Technologies
- Python 3.x
- Selenium WebDriver
- pytest framework
- webdriver-manager (auto ChromeDriver)

## 📋 Test Coverage — 20 Test Cases

### Login Module (TC01–TC10)
| ID | Type | Scenario |
|----|------|----------|
| TC01 | ✅ Positive | Valid login with correct credentials |
| TC02 | ✅ Positive | Login page title verification |
| TC03 | ✅ Positive | Forgot password link navigation |
| TC04 | ✅ Positive | Password field masked verification |
| TC05 | ✅ Positive | Login button visible and enabled |
| TC06 | ❌ Negative | Invalid password shows error |
| TC07 | ❌ Negative | Invalid username shows error |
| TC08 | ❌ Negative | Empty username shows required error |
| TC09 | ❌ Negative | Empty password shows required error |
| TC10 | ❌ Negative | Both fields empty shows errors |

### Logout Module (TC11–TC20)
| ID | Type | Scenario |
|----|------|----------|
| TC11 | ✅ Positive | Successful logout redirects to login |
| TC12 | ✅ Positive | Dashboard loads after login |
| TC13 | ✅ Positive | Logout option visible in dropdown |
| TC14 | ✅ Positive | Page title correct after login |
| TC15 | ✅ Positive | Refresh after logout stays on login |
| TC16 | ❌ Negative | Dashboard access after logout redirects |
| TC17 | ❌ Negative | Back button after logout tested |
| TC18 | ❌ Negative | Username field case sensitivity |
| TC19 | ❌ Negative | Special characters in username rejected |
| TC20 | ❌ Negative | Long username input rejected |

## ▶️ How to Run

### Install dependencies
pip install -r requirements.txt

### Run all tests
python -m pytest tests/ -v

### Run with HTML report
python -m pytest tests/ -v --html=reports/report.html

## 📁 Project Structure
OrangeHRM-Selenium-Testing/

├── tests/

│   ├── test_login.py       # Login test cases TC01-TC10

│   └── test_logout.py      # Logout test cases TC11-TC20

├── utils/

│   └── driver_setup.py     # Browser setup

├── test_cases_excel/

│   └── OrangeHRM_TestCases.xlsx  # Manual test cases

├── requirements.txt

└── README.md

## ✅ Test Results
All 20 test cases passed successfully!
- 10 Positive test cases ✅
- 10 Negative test cases ✅
