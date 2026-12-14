"""BasePage: shared explicit-wait wrappers and navigation helpers for every page object."""
import random

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    PATH = ""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, config.TIMEOUT)

    # ---- navigation -------------------------------------------------
    def open(self, path=None):
        self.driver.get(config.BASE_URL + (self.PATH if path is None else path))
        return self

    def back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    @property
    def current_url(self):
        return self.driver.current_url

    def wait_for_url(self, fragment):
        self.wait.until(EC.url_contains(fragment))
        return self

    def _demo_pause(self):
        """Optional slow-motion for live demos (pytest --slow 2). Off by default (0).
        Uses Selenium's ActionChains.pause(), not time.sleep(); never used for synchronization."""
        if config.SLOW_MO:
            ActionChains(self.driver).pause(config.SLOW_MO).perform()

    # ---- element helpers (all use WebDriverWait) --------------------
    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Wait until at least one element exists, then return all of them."""
        return self.wait.until(lambda d: d.find_elements(*locator) or False)

    def find_all_now(self, locator):
        """No waiting - returns [] when nothing matches (e.g. empty cart)."""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        for attempt in range(3):               # exception handling: flaky re-render / overlay
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                self._demo_pause()
                return
            except (StaleElementReferenceException, ElementClickInterceptedException):
                if attempt == 2:
                    raise

    def type_text(self, locator, text):
        element = self.find_visible(locator)
        element.clear()
        if text and config.HUMAN_TYPING:
            # demo mode: one key at a time with a short random gap, like a person typing
            # send_keys() per letter does not re-click the field. Repeated clicks can act
            # as a double-click, which selects the text so the next letter replaces it.
            for char in text:
                element.send_keys(char)
                ActionChains(self.driver).pause(random.uniform(0.08, 0.25)).perform()
        elif text:
            element.send_keys(text)
        self._demo_pause()

    def get_text(self, locator):
        return self.find_visible(locator).text

    def get_value(self, locator):
        return self.find_visible(locator).get_attribute("value")

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_gone(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False