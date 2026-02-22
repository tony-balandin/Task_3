# Stellar Burgers UI tests (Sprint 3)

## Install
```bash
python3 -m pip install -r requirements.txt
```

## Run tests in both browsers (Chrome + Firefox)
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## Run only one browser
```bash
pytest --browser=chrome --alluredir=allure-results
pytest --browser=firefox --alluredir=allure-results
```

## Headless mode
Set env var:
```bash
HEADLESS=1 pytest --alluredir=allure-results
```

Notes:
- ChromeDriver / GeckoDriver must be available in PATH.
