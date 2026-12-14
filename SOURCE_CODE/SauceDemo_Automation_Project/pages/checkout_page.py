from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Checkout step one - customer information."""
    PATH = config.CHECKOUT_ONE_PATH

    TITLE = (By.CSS_SELECTOR, ".title")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_until_loaded(self):
        self.wait_for_url("checkout-step-one.html")
        self.find_visible(self.TITLE)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def fill_information(self, first, last, postal):
        self.type_text(self.FIRST_NAME, first)
        self.type_text(self.LAST_NAME, last)
        self.type_text(self.POSTAL_CODE, postal)

    def continue_to_overview(self):
        self.click(self.CONTINUE)

    def submit(self, first, last, postal):
        self.fill_information(first, last, postal)
        self.continue_to_overview()

    def cancel(self):
        self.click(self.CANCEL)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def last_name_value(self):
        return self.get_value(self.LAST_NAME)
