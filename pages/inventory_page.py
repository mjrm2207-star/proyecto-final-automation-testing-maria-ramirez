from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage, logger


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CART = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def heading(self):
        return self.text(self.TITLE)

    def sort_by_price_ascending(self):
        logger.info("Ordenar catálogo de menor a mayor precio")
        dropdown = self.wait.until(EC.element_to_be_clickable(self.SORT))
        Select(dropdown).select_by_value("lohi")

    def prices(self):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.PRICES))
        return [Decimal(item.text.removeprefix("$")) for item in items]

    def add_product(self, product_slug):
        self.click((By.ID, f"add-to-cart-{product_slug}"))

    def open_cart(self):
        self.click(self.CART)
