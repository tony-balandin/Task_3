import pytest
import allure

import sys
from pathlib import Path

# Ensure 'src' is on PYTHONPATH so 'stellar_burgers' can be imported without installation
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / 'src'
if SRC_PATH.exists():
    sys.path.insert(0, str(SRC_PATH))


from stellar_burgers.config import Config
from stellar_burgers.api_client import StellarApiClient
from stellar_burgers.helpers import random_email, random_password, random_name, auth_header
from stellar_burgers.webdriver_factory import WebDriverFactory


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=["all", "chrome", "firefox"],
        help="Browser to run tests: chrome, firefox, or all",
    )


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        opt = metafunc.config.getoption("--browser")
        if opt == "all":
            metafunc.parametrize("browser_name", ["chrome", "firefox"])
        else:
            metafunc.parametrize("browser_name", [opt])


@pytest.fixture
def api():
    return StellarApiClient()


@pytest.fixture
def driver(browser_name):
    drv = WebDriverFactory.create(browser_name)

    yield drv
    drv.quit()


@pytest.fixture
def base_url():
    return Config.BASE_URL


@pytest.fixture
def user_data():
    return {
        "email": random_email(),
        "password": random_password(),
        "name": random_name(),
    }


@pytest.fixture
def registered_user(api: StellarApiClient, user_data):
    with allure.step("Create user via API"):
        resp = api.post("/auth/register", json=user_data)
        assert resp.status_code == 200, f"User not created: {resp.status_code} {resp.json}"

    access_token = resp.json.get("accessToken") or resp.json.get("access_token")
    refresh_token = resp.json.get("refreshToken") or resp.json.get("refresh_token")

    user = {
        **user_data,
        "access_token": access_token,
        "refresh_token": refresh_token,
    }

    yield user

    # cleanup
    if access_token:
        with allure.step("Delete user via API"):
            api.delete("/auth/user", headers=auth_header(access_token))
