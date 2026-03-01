import sys
from pathlib import Path

import allure
import pytest

# Ensure 'src' is on PYTHONPATH so 'stellar_burgers' can be imported without installation
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_PATH = PROJECT_ROOT / "src"
if SRC_PATH.exists():
    sys.path.insert(0, str(SRC_PATH))

from stellar_burgers.api_client import StellarApiClient
from stellar_burgers.helpers import auth_header, build_user_data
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
def api() -> StellarApiClient:
    return StellarApiClient()


@pytest.fixture
def user_cleanup(api: StellarApiClient):
    """Collect created users' access tokens and delete them after the test.

    Tests call the returned function with an access token.
    """
    tokens: list[str] = []

    def add(access_token: str | None):
        if access_token:
            tokens.append(access_token)

    yield add

    for token in tokens:
        with allure.step("Delete user via API"):
            api.delete("/auth/user", headers=auth_header(token))


@pytest.fixture
def registered_user(api: StellarApiClient, user_cleanup):
    """Precondition: create a unique user and schedule deletion after the test."""
    user_data = build_user_data()
    with allure.step("Create user via API"):
        resp = api.post("/auth/register", json=user_data)

    access_token = resp.json.get("accessToken") or resp.json.get("access_token")
    user_cleanup(access_token)
    return user_data


@pytest.fixture
def driver(browser_name):
    drv = WebDriverFactory.create(browser_name)

    yield drv
    drv.quit()


