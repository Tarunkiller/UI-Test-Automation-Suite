import os
import time
from typing import List
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from utils.logger import get_logger

logger = get_logger(__name__)

class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url: str) -> None:
        logger.info(f"Navigating to URL: {url}")
        self.driver.get(url)

    def get_element(self, locator: tuple) -> WebElement:
        logger.info(f"Waiting for presence of element with locator: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))

    def get_elements(self, locator: tuple) -> List[WebElement]:
        logger.info(f"Waiting for presence of elements with locator: {locator}")
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click_element(self, locator: tuple) -> None:
        logger.info(f"Clicking element: {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def click_element_js(self, locator: tuple) -> None:

        logger.info(f"Clicking element with JS: {locator}")
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def type_into(self, locator: tuple, text: str, clear_first: bool = True) -> None:

        logger.info(f"Typing '{text}' into element: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        logger.info(f"Extracting text from element: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def select_dropdown_by_value(self, locator: tuple, value: str) -> None:
        logger.info(f"Selecting dropdown by value '{value}' at: {locator}")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        select = Select(element)
        select.select_by_value(value)

    def is_element_displayed(self, locator: tuple, timeout: int = 10) -> bool:
        logger.info(f"Checking if element is displayed: {locator}")
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def is_element_present(self, locator: tuple) -> bool:
        logger.info(f"Checking if element is present without waiting: {locator}")
        try:
            return len(self.driver.find_elements(*locator)) > 0
        except Exception:
            return False




    def take_screenshot(self, name: str) -> str:
        # Create reports/screenshots folder
        screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports", "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filepath = os.path.join(screenshots_dir, f"{name}_{timestamp}.png")
        self.driver.save_screenshot(filepath)
        logger.info(f"Screenshot taken and saved at: {filepath}")
        return filepath
