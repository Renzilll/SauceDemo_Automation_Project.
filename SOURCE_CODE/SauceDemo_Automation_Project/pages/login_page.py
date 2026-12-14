from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = config.LOGIN_PATH

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE = (By.CSS_SELECTOR, ".error-button")
    LOGO = (By.XPATH, "//div[@class='login_logo']")

    def login(self, username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def close_error(self):
        self.click(self.ERROR_CLOSE)

    def is_error_hidden(self):
        return self.is_gone(self.ERROR_MESSAGE)

    def is_displayed(self):
        return self.is_visible(self.LOGIN_BUTTON, timeout=config.TIMEOUT)

    def login_button_label(self):
        return self.find_visible(self.LOGIN_BUTTON).get_attribute("value")

    def username_placeholder(self):
        return self.find_visible(self.USERNAME).get_attribute("placeholder")
