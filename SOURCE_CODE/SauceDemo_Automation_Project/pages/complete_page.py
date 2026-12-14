from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class CompletePage(BasePage):
    """Checkout complete / order confirmation."""
    PATH = config.CHECKOUT_COMPLETE_PATH

    TITLE = (By.CSS_SELECTOR, ".title")
    HEADER = (By.CSS_SELECTOR, ".complete-header")
    TEXT = (By.CSS_SELECTOR, ".complete-text")
    IMAGE = (By.CSS_SELECTOR, ".pony_express")
    BACK_HOME = (By.ID, "back-to-products")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def wait_until_loaded(self):
        self.wait_for_url("checkout-complete.html")
        self.find_visible(self.HEADER)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_header(self):
        return self.get_text(self.HEADER)

    def get_message(self):
        return self.get_text(self.TEXT)

    def image_displayed(self):
        return self.find_visible(self.IMAGE).is_displayed()

    def cart_badge_present(self):
        return bool(self.find_all_now(self.CART_BADGE))

    def back_home(self):
        self.click(self.BACK_HOME)
