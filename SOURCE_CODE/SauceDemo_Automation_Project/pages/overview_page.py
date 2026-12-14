from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage
from utilities.helpers import parse_money


class OverviewPage(BasePage):
    """Checkout step two - order summary."""
    PATH = config.CHECKOUT_TWO_PATH

    TITLE = (By.CSS_SELECTOR, ".title")
    NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    PAYMENT_INFO = (By.CSS_SELECTOR, "[data-test='payment-info-label']")
    SHIPPING_INFO = (By.CSS_SELECTOR, "[data-test='shipping-info-label']")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    FINISH = (By.ID, "finish")
    CANCEL = (By.ID, "cancel")

    def wait_until_loaded(self):
        self.wait_for_url("checkout-step-two.html")
        self.find_visible(self.TITLE)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_item_names(self):
        return [e.text for e in self.find_all(self.NAMES)]

    def get_item_prices(self):
        return [parse_money(e.text) for e in self.find_all(self.PRICES)]

    def get_subtotal(self):
        return parse_money(self.get_text(self.SUBTOTAL))

    def get_tax(self):
        return parse_money(self.get_text(self.TAX))

    def get_total(self):
        return parse_money(self.get_text(self.TOTAL))

    def summary_labels_visible(self):
        return self.is_visible(self.PAYMENT_INFO) and self.is_visible(self.SHIPPING_INFO)

    def cancel(self):
        self.click(self.CANCEL)

    def finish(self):
        self.click(self.FINISH)
