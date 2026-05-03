from pages.base_page import BasePage
from locators.locators import CheckoutPageLocators

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_checkout(self):
        self.click_element(CheckoutPageLocators.CHECKOUT_BUTTON)

    def fill_checkout_form(self, first_name="", last_name="", postal_code=""):
        if first_name:
            self.type_into(CheckoutPageLocators.FIRST_NAME_FIELD, first_name)
            
        if last_name:
            self.type_into(CheckoutPageLocators.LAST_NAME_FIELD, last_name)

        if postal_code:
            self.type_into(CheckoutPageLocators.POSTAL_CODE_FIELD, postal_code)

        self.click_element_js(CheckoutPageLocators.CONTINUE_BUTTON)



    def get_error_message(self):
        return self.get_text(CheckoutPageLocators.ERROR_MESSAGE)
