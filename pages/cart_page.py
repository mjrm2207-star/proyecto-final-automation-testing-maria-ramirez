from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    PRODUCT = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT = (By.ID, "checkout")

    def product_name(self):
        return self.text(self.PRODUCT)

    def start_checkout(self):
        self.click(self.CHECKOUT)
