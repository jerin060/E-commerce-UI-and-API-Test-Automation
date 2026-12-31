# E-commerce UI and API Test Automation

Automated tests for the [Practice Software Testing](https://practicesoftwaretesting.com) demo shop, built with Python, pytest and Playwright.

## Features
- **API and UI testing** in one framework
- **Page Object Model** for UI pages
- **Data-driven tests** from JSON files
- **Positive, negative, boundary and access control** cases
- **HTML and JUnit reports**, with screenshots and traces for UI failures
- **GitHub Actions** workflow

## Coverage
| Area | API | UI |
|---|---|---|
| Products and search | 4 | 5 |
| Registration, login, access | 11 | 5 |
| Cart | 8 | 4 |
| Checkout | 4 | 4 |
| **Total: 45** | **27** | **18** |

## Project structure
```
.github/workflows/   CI workflow
data/                test data (JSON)
docs/                manual, Excel report and test plan, AI validation log
pages/               page objects
tests/api/           API tests
tests/ui/            UI tests
utils/               data builders, loader, schemas
conftest.py          shared fixtures
pytest.ini           settings and markers
```

## Setup
Requires Python 3 and Git.
```bash
git clone https://github.com/YOUR_USERNAME/ecommerce-qa.git
cd ecommerce-qa
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

## Run
```bash
pytest                      # everything
pytest tests/api            # API only
pytest tests/ui --headed    # UI with a visible browser
pytest -m smoke             # critical tests
pytest -m negative          # also: functional, boundary, security, e2e
```
Set `API_URL` and `UI_URL` to run against another copy of the shop.

## Reports
- `reports/report.html`: results of the last run
- `reports/junit.xml`: results for CI tools
- `test-results/`: screenshots and traces of failed UI tests
- `docs/QA_Test_Report.xlsx`: test plan, test cases, bug report and summary

## CI
Smoke tests run on pull requests. Pushes to `main` and manual runs also run the full suite. Reports are uploaded as artifacts.

## Notes
The target is a shared public demo, so tests create their own customers and carts. Failures can also come from the site being down or changed.
