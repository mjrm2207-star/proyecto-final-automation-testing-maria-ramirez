import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        logger.info("Abrir SauceDemo")
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN)

    def error_message(self):
        return self.text(self.ERROR)
