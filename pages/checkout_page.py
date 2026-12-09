from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutInformationPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")

    def enter_shipping_data(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE)


class CheckoutOverviewPage(BasePage):
    PRODUCT = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    FINISH = (By.ID, "finish")

    def product_name(self):
        return self.text(self.PRODUCT)

    def finish_order(self):
        self.click(self.FINISH)


class CheckoutCompletePage(BasePage):
    CONFIRMATION = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def confirmation_message(self):
        return self.text(self.CONFIRMATION)
