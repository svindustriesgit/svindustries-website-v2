# Selenium Tests (POM)

## Setup
```
pip install -r requirements_tests.txt
```

## Running
```
pytest -q
```

### Drivers
- Default: uses **chromedriver** available on PATH.
- To use a specific binary, set env vars: `CHROME_BIN` and `CHROMEDRIVER`.

## Structure
- `pages/` contains Page Objects.
- `test_*.py` files contain test scenarios.
