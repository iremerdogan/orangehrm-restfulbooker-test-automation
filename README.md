# Playwright Pytest Project

## Overview
This project contains automated tests for both **API** and **UI** using Playwright and pytest.

- **API Tests** — Restful Booker: full booking lifecycle (Authentication, CRUD operations)
- **UI Tests** — OrangeHRM: login scenarios using Page Object Model (POM)

---

## Project Structure

```
playwright_pytest_project/
├── tests/
│   ├── api/
│   │   ├── test_auth.py
│   │   ├── test_booking_crud.py
│   │   └── data.json
│   └── ui/
│       ├── test_login_orangehrm.py
│       └── data.json
├── pages/
│   ├── orangehrm_loginPage.py
│   └── orangehrm_homePage.py
├── reports/
├── config.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

---

## Test Scenarios

### API Tests — Restful Booker
| Step | Method | Endpoint | Description |
|------|--------|----------|-------------|
| 1 | POST | `/auth` | Retrieve authentication token |
| 2 | POST | `/booking` | Create a new booking |
| 3 | PUT | `/booking/{id}` | Full update of booking |
| 4 | PATCH | `/booking/{id}` | Partial update of booking |
| 5 | DELETE | `/booking/{id}` | Delete booking |
| 6 | GET | `/booking/{id}` | Verify deletion (expected: 404) |

### UI Tests — OrangeHRM
| Scenario | Credentials | Expected Result |
|----------|-------------|-----------------|
| Positive Login | Valid username & password | Dashboard is visible |
| Negative Login | Invalid username | Error message is visible |

---

## Technologies Used
- [Python 3.x](https://www.python.org/)
- [Playwright](https://playwright.dev/python/)
- [pytest](https://docs.pytest.org/)
- [pytest-html](https://pytest-html.readthedocs.io/) — HTML reporting
- [pytest-playwright](https://pypi.org/project/pytest-playwright/)
- Page Object Model (POM) pattern

---

## Setup

### 1. Clone the repository
```bash
git clone <repository-url>
cd playwright_pytest_project
```

### 2. Create virtual environment

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers
```bash
playwright install
```

---

## How to Run

> Make sure your virtual environment is activated before running tests.

### Run all tests
```bash
pytest
```

### Run only API tests
```bash
pytest tests/api/
```

### Run only UI tests
```bash
pytest tests/ui/
```

### Run a specific test file
```bash
pytest tests/api/test_auth.py
pytest tests/api/test_booking_crud.py
pytest tests/ui/test_login_orangehrm.py
```

### Run with HTML report
```bash
pytest --html=reports/report.html
```

### Run in verbose mode
```bash
pytest -v
```

### Run with print output visible
```bash
pytest -s
```

---

## Configuration

`config.py` stores base URLs, endpoints, and headers used across all API tests.

```python
BASE_URL = "https://restful-booker.herokuapp.com"
AUTH_ENDPOINT = "/auth"
BOOKING_ENDPOINT = "/booking/"
HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
```

---

## Test Data

Test data is stored in `data.json` files under each test directory.

- `tests/api/data.json` — booking and authentication data
- `tests/ui/data.json` — OrangeHRM login credentials (valid and invalid)

---

## Reports

HTML reports are generated under the `reports/` directory after each test run.

**Linux / macOS:**
```
file:///home/<username>/playwright_pytest_project/reports/report.html
```

**Windows:**
```
file:///C:/Users/<username>/playwright_pytest_project/reports/report.html
```

---

## Notes

- UI tests run in **headed mode** by default (browser opens visibly). This can be changed in `conftest.py` by setting `headless=True`.
- API tests do not require a browser.
- Both test suites are independent and can be run separately.



## 🤝 Contributing

This is a personal portfolio project. Suggestions and feedback are welcome!


## 📧 Contact

- GitHub: https://github.com/iremerdogan
- LinkedIn: https://linkedin.com/in/irem-nur-erdoğan
- Email: iremnurerdogan@protonmail.com
