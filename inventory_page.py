from pages.base_page import BasePage
from locators.locators import InventoryPageLocators

class InventoryPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def logout(self):
        self.click_element(InventoryPageLocators.MENU_BUTTON)
        # Handle slide-in animation
        import time
        time.sleep(1)
        self.click_element_js(InventoryPageLocators.LOGOUT_LINK)



    def add_backpack_to_cart(self):
        self.click_element(InventoryPageLocators.ADD_TO_CART_BACKPACK)

    def remove_backpack_from_cart(self):
        self.click_element(InventoryPageLocators.REMOVE_FROM_CART_BACKPACK)

    def get_cart_badge_count(self):
        if self.is_element_present(InventoryPageLocators.SHOPPING_CART_BADGE):
            return self.get_text(InventoryPageLocators.SHOPPING_CART_BADGE)
        return "0"


    def click_shopping_cart(self):
        self.click_element(InventoryPageLocators.SHOPPING_CART_LINK)

    def sort_products_by(self, value):
        # valid values on saucedemo: 'az', 'za', 'lohi', 'hilo'
        self.select_dropdown_by_value(InventoryPageLocators.PRODUCT_SORT_DROPDOWN, value)
