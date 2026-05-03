# CI/CD Integration Strategy

## Pipeline

The pipeline runs on two triggers:
- **Every PR** — runs the full test suite, blocks merge on failure
- **Nightly at 02:00 UTC** — catches environment drift

## CircleCI Config

The `.circleci/config.yml` runs tests inside the official Playwright Python Docker image on CircleCI — which includes all browser binaries with no extra installation needed.

Locally, tests run directly with Python and Chrome.
Tests run headless, upload the HTML report and JUnit XML as artifacts,
and fail the build if any test fails.
    
## Authentication

`auth.json` is gitignored. In CI it is stored as a CircleCI Context 
secret (`AUTH_JSON`) and injected at runtime:

```bash
echo $AUTH_JSON > auth.json
```

## Flaky Tests

Two retries configured via `pytest-rerunfailures`. If a test fails 
consistently it gets skipped with a ticket reference until fixed.

## Metrics

- Pass rate — target ≥ 95%
- Suite runtime — target < 3 minutes
- Flaky test rate — should trend down over time