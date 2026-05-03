# Roadtrippers E2E Test Suite
### Automation QA Engineer — Technical Assessment

---

## Why Playwright?

I chose Playwright with Python over Cypress and Selenium for a few practical reasons. 
Roadtrippers is a heavy React SPA that loads Mapbox tiles, renders iframes for promos 
and cookies, and relies on Google OAuth — all things that trip up simpler frameworks. 
Playwright handles multi-origin iframes natively, has proper auto-waiting built into 
every locator, and lets you inject a saved browser session via `storageState` which 
solved the authentication problem cleanly. Python was the natural pairing given the 
existing codebase context.

---

## Project Structure
Roadtrippers/
├── .circleci/
│   └── config.yml              # CircleCI pipeline — develop (full) + main (smoke) + nightly
├── pages/
│   └── trip_page.py            # Page Object Model — all selectors, actions and logging
├── tests/
│   ├── ui/
│   │   ├── test_happy_path.py  # Smoke + Happy path tests
│   │   ├── test_negative.py    # Negative scenarios — unauth + trip limit
│   │   ├── test_edge_cases.py  # Edge cases — invalid city input
│   │   └── test_performance.py # Performance threshold tests
│   └── api/
│       ├── test_api_happy_path.py   # API happy path — sorting + structure
│       ├── test_api_negative.py     # API negative — invalid user IDs
│       └── test_api_edge_cases.py   # API edge cases — page sizes
├── utils/
│   ├── init.py
│   ├── thresholds.py           # Centralized timeouts and performance thresholds
│   ├── status_codes.py         # HTTP status code constants (HTTP_OK, HTTP_NOT_FOUND)
│   ├── endpoints.py            # API base URL and endpoints loaded from .env
│   ├── base_api.py             # Base API class — GET, POST, PUT, DELETE with logging
│   ├── api_client.py           # ApiClient extending BaseAPI — trip-specific methods
│   └── logger.py               # Centralized logger with timestamps
├── reports/
│   ├── screenshots/            # Per-test PNG screenshots — auto generated
│   ├── report.html             # Visual HTML report with embedded screenshots
│   ├── test_results.xml        # JUnit XML for CI/CD — parsed by CircleCI
│   └── test_logs.txt           # Full test logs with timestamps
├── conftest.py                 # Browser fixtures + screenshot hook + authenticated_page teardown
├── .env                        # BASE_URL and USER_ID — gitignored
├── .env.example                # Template for .env
├── auth.json                   # Playwright session state — gitignored
├── requirements.txt            # Python dependencies
├── pytest.ini                  # pytest config — reruns, markers, log settings
└── README.md

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Environment variables

```bash
cp .env.example .env
# Edit .env and add:
# BASE_URL=https://maps.roadtrippers.com
# USER_ID=your_user_id
```

### 3. Authentication

The site only supports Google OAuth. Since Google blocks OAuth in automated 
browsers for security reasons, and the standard registration form was returning 
HTTP 405 during development (third-party API outage), authentication is handled 
via session injection.

To generate `auth.json`:
```bash
playwright open --save-storage=auth.json https://maps.roadtrippers.com
```

Log in manually with Google, close the browser. The session is saved to `auth.json` 
and reused across all authenticated tests. This file is gitignored — in CI it is 
injected via an environment variable (see CI section below).

### 4. Run the tests

```bash
# Full suite
pytest tests/ -v

# UI tests only
pytest tests/ui/ -v

# API tests only
pytest tests/api/ -v

# Smoke tests only (production)
pytest tests/ -v -m smoke

# With browser visible
pytest tests/ --headed
```

After each run, reports are generated automatically:
- `reports/report.html` — visual report with screenshots per test
- `reports/test_results.xml` — JUnit XML for CI/CD systems
- `reports/screenshots/` — individual PNG per test
- `reports/test_logs.txt` — full logs with timestamps

---

## Test Cases

### UI Tests

| # | Test | File | Type | What it checks |
|---|---|---|---|---|
| 1 | `test_map_loads` | ui/test_happy_path.py | Smoke | Map canvas renders on page load |
| 2 | `test_happy_path` | ui/test_happy_path.py | Happy Path | Full flow: Chicago → Denver → LA, saved in My Trips |
| 3 | `test_unauthenticated_trip_not_saved` | ui/test_negative.py | Negative | Unauthenticated users see sign-up prompt |
| 4 | `test_trip_limit_shows_membership_modal` | ui/test_negative.py | Negative | Free account cannot create more than 1 trip |
| 5 | `test_invalid_city_shows_error` | ui/test_edge_cases.py | Edge Case | Invalid city keeps form visible without crashing |
| 6 | `test_map_load_performance` | ui/test_performance.py | Performance | Map loads within 5000ms threshold |
| 7 | `test_page_load_performance` | ui/test_performance.py | Performance | Page DOM loads within 5000ms threshold |

### API Tests

| # | Test | File | Type | What it checks |
|---|---|---|---|---|
| 8 | `test_trips_api_sorting` | api/test_api_happy_path.py | API Happy Path | Trips API returns 200 for 3 different sort orders |
| 9 | `test_trips_api_response_structure` | api/test_api_happy_path.py | API Happy Path | Response is a valid JSON list |
| 10 | `test_trips_api_invalid_user` | api/test_api_negative.py | API Negative | Non-existing user returns 404 |
| 11 | `test_trips_api_edge_page_sizes` | api/test_api_edge_cases.py | API Edge Case | Page sizes 1 and 50 return valid responses |

---

## CI/CD — CircleCI

### Pipeline

| Trigger | Workflow | Tests | Why |
|---|---|---|---|
| Push to `develop` | `develop` | Full suite | Catches regressions before merge |
| Push to `main` | `production` | Smoke only | Fast verification on production branch |
| Nightly 02:00 UTC | `nightly` | Full suite | Catches environment drift |

### Pipeline steps

1. Checkout code
2. Restore pip cache
3. Install dependencies from `requirements.txt`
4. Inject `auth.json` from CI secret
5. Inject `.env` from CI secrets
6. Run tests
7. Upload artifacts

### Artifacts uploaded on every run

| Artifact | Purpose |
|---|---|
| `reports/report.html` | Visual HTML report with per-test screenshots |
| `reports/test_results.xml` | JUnit XML — parsed by CircleCI for per-test results |
| `reports/screenshots/` | Individual PNG screenshots per test |
| `reports/test_logs.txt` | Full timestamped logs for debugging |

### Authentication in CI

`auth.json` and `.env` are stored as encrypted CircleCI Context secrets 
(`AUTH_JSON`, `BASE_URL`, `USER_ID`) and injected at runtime. 
Only project admins can manage these secrets.
No credentials are ever committed to version control.

### Flaky test strategy

Any test with a failure rate above 5% over 7 days is quarantined with 
`@pytest.mark.skip` and a ticket reference. Two retries are configured 
via `pytest-rerunfailures` to absorb transient network blips.

### Metrics tracked

| Metric | Target | Why |
|---|---|---|
| Pass rate | ≥ 95% on main | Primary health signal |
| Mean time to detect | < 15 min | Keeps feedback loop tight |
| Flaky test rate | Trending down | Early signal of instability |
| Suite runtime | < 3 min | Triggers parallelization discussion |

---

## Trade-offs & Honest Notes

**Authentication** — Google OAuth cannot be automated in headless browsers. 
The workaround (session injection) works well but requires manual renewal 
when the session expires. The real fix is requesting a test account with 
email/password credentials from the dev team.

**Locator discovery** — Chrome DevTools crashes with `STATUS_BREAKPOINT` 
when inspecting elements inside the trip creation modal. Locators were 
found using `playwright codegen` and `page.pause()` with the Playwright 
Inspector instead.

**Membership modal** — Free accounts hit a trip limit during testing. 
Handled via `authenticated_page` fixture which automatically deletes 
the trip after each test via teardown. A paid test account would 
eliminate this entirely.

**Waits** — All waits use explicit element state (`wait_for(state="visible/hidden")`). 
No arbitrary `sleep()` calls. All timeout values live in `utils/thresholds.py`.

**Screenshots** — Cookie and promo banners may appear in screenshots for 
unauthenticated tests since they use a fresh browser context without `auth.json`.

**API testing** — API tests use Playwright's `page.request` with session 
cookies from `auth.json`. User ID and base URL are stored in `.env` via 
`python-dotenv` — never hardcoded. The `ApiClient` extends `BaseAPI` 
which logs every request and response with timestamps.

**Database assertions** — Tests validate state at the UI and API level only. 
No direct database access was implemented — in a real project this would 
mean asserting trip creation directly in the DB to avoid false positives 
from UI rendering issues. This would require DB credentials and access 
from the dev team.  

## Test Evidence

A pre-run test report is available in the `test-evidence/` folder:
- `test-evidence/report.html` — open in browser to see full results with screenshots
- `test-evidence/test_logs.txt` — timestamped logs
- `test-evidence/test_results.xml` — JUnit XML
- `test-evidence/screenshots/` — per-test PNG screenshots