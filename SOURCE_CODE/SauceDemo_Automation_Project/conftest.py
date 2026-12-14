"""Shared fixtures, command-line options and the screenshot-on-failure hook."""
import os

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.helpers import safe_filename, timestamp

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")


# ---------------------------------------------------------------- options
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.BROWSER,
                     help="chrome (default) or firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="run the browser without a window")
    parser.addoption("--human", action="store_true", default=False,
                     help="demo mode: type like a person and pause 3 seconds after every action")
    parser.addoption("--slow", action="store", type=float, default=0,
                     help="demo mode: pause N seconds after each click/typing, e.g. --slow 2")


# ---------------------------------------------------------------- driver
def _build_driver(name: str, headless: bool):
    name = name.lower()
    if name == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-notifications")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        # stop Chrome's "change your password" popup from blocking clicks
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        if headless:
            options.add_argument("--headless=new")
        return webdriver.Chrome(options=options)
    if name == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)
        browser.maximize_window()
        return browser
    raise ValueError(f"Unsupported browser: {name}")


@pytest.fixture
def driver(request):
    """Browser setup / teardown. Only explicit waits are used (no implicit wait)
    so the two mechanisms never stack up and slow down negative checks."""
    human = request.config.getoption("--human")
    config.HUMAN_TYPING = human
    config.SLOW_MO = request.config.getoption("--slow") or (3 if human else 0)
    browser = _build_driver(request.config.getoption("--browser"),
                            request.config.getoption("--headless"))
    yield browser
    browser.quit()


# ---------------------------------------------------------------- page fixtures
@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def login_as(driver):
    """Factory: log in with any account and return the InventoryPage."""
    def _login(username=config.USERNAME, password=config.PASSWORD):
        LoginPage(driver).open().login(username, password)
        return InventoryPage(driver)
    return _login


@pytest.fixture
def inventory_page(login_as):
    return login_as().wait_until_loaded()


@pytest.fixture
def cart_page(inventory_page, driver):
    """Cart page that already contains SELECTED_ITEMS."""
    inventory_page.add_products(config.SELECTED_ITEMS)
    inventory_page.open_cart()
    return CartPage(driver).wait_until_loaded()


@pytest.fixture
def checkout_page(cart_page, driver):
    cart_page.proceed_to_checkout()
    return CheckoutPage(driver).wait_until_loaded()


@pytest.fixture
def overview_page(checkout_page, driver):
    c = config.CUSTOMER
    checkout_page.submit(c["first"], c["last"], c["postal"])
    return OverviewPage(driver).wait_until_loaded()


@pytest.fixture
def complete_page(overview_page, driver):
    overview_page.finish()
    return CompletePage(driver).wait_until_loaded()


# ---------------------------------------------------------------- screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot for failed tests (and for xfail 'observation' tests so the
    behaviour is documented). File names are unique per test + worker + timestamp, so
    parallel runs (pytest-xdist) never overwrite each other."""
    outcome = yield
    report = outcome.get_result()

    failed = report.failed
    xfailed = report.skipped and hasattr(report, "wasxfail")
    if report.when not in ("setup", "call") or not (failed or xfailed):
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return
    try:
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        worker = os.environ.get("PYTEST_XDIST_WORKER", "main")
        name = f"{safe_filename(item.nodeid)}__{worker}__{timestamp()}.png"
        path = os.path.join(SCREENSHOT_DIR, name)
        browser.save_screenshot(path)

        html = item.config.pluginmanager.getplugin("html")
        if html is not None:                                   # embed in the HTML report
            extras = getattr(report, "extras", None) or getattr(report, "extra", [])
            extras.append(html.extras.png(browser.get_screenshot_as_base64(), name))
            report.extras = extras
            report.extra = extras
    except WebDriverException as exc:                          # browser already closed/crashed
        print(f"[screenshot skipped] {exc.__class__.__name__}")
