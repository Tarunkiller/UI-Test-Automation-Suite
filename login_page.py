from pages.base_page import BasePage
from locators.locators import LoginPageLocators

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        self.type_into(LoginPageLocators.USERNAME_FIELD, username)
        self.type_into(LoginPageLocators.PASSWORD_FIELD, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)

    def is_login_button_displayed(self):
        return self.is_element_displayed(LoginPageLocators.LOGIN_BUTTON)
