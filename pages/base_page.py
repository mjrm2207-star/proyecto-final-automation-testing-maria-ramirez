import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


logger = logging.getLogger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        logger.info("Clic en %s", locator[1])
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, value):
        logger.info("Completar campo %s", locator[1])
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(value)

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text
