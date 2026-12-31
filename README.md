# E-commerce Test Automation Framework (UI + API)

![Tests](https://github.com/jerin060/ecommerce-qa-automation/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-framework-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-UI%20%2B%20API-2EAD33)
![Pattern](https://img.shields.io/badge/Design-Page%20Object%20Model-orange)

**Application under test:** [Practice Software Testing](https://practicesoftwaretesting.com) (demo e-commerce shop)

## Dashboard
![Test dashboard](docs/images/report.png)

## Test Summary
| Level | Executed | Passed | Failed |
|---|---|---|---|
| UI | 18 | 18 | 0 |
| API | 27 | 27 | 0 |
| **Total** | **45** | **45** | **0** |

## Test report

- **[Test Report (Google Sheet)](https://docs.google.com/spreadsheets/d/1sfE9qY-c8C4eeGunKmn9Rpl7OdhsS8eBQYe_quyuBOE/edit?usp=sharing)**: test summary, test plan, test cases and bug reports.

## Tools
`Python` `pytest` `Playwright` `jsonschema` `pytest-html` `GitHub Actions` `Excel`

## Scope
| In scope | Out of scope |
|---|---|
| Login, registration, access control | Performance and load |
| Products and search | Admin panel |
| Cart and checkout | Other browsers, live postcode lookup |

## Test Approach
- **Types:** functional, negative, boundary, security, end-to-end
- **Suites:** smoke and regression
- **Design:** Page Object Model, data-driven tests, isolated test data

## Quality Practices
- **Quality gate:** smoke tests on pull requests
- **Regression:** full suite on `main`
- **Defect prevention:** negative, boundary and security cases
- **Reliability:** traces on UI failures, no automatic retries
- **AI-assisted testing:** AI-drafted tests

## Deliverables
- [Test plan, test cases, bug report and summary](docs/QA_Test_Report.xlsx)
- [CI workflow](.github/workflows/tests.yml)

## How to Run
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                           # regression
pytest -m smoke                  # smoke
python tools/build_dashboard.py  # dashboard
```

## Repository Structure
```
ecommerce-qa-automation/
├── .github/workflows/   # CI pipeline
├── data/                # test data (JSON)
├── docs/                # test documents
├── pages/               # page objects
├── tests/
│   ├── api/             # API tests
│   └── ui/              # UI tests
├── tools/               # dashboard builder
├── utils/               # helpers
├── conftest.py          # fixtures
├── pytest.ini           # settings
└── requirements.txt
```

## Author


**Jarin Akther** - SQA Engineer

<div>
  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/jarin-akther-analyst)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/jerin060)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jarinakther.analytics@gmail.com)

</div>
