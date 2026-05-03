from pages.base_page import BasePage
from locators.locators import SearchPageLocators

class SearchPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def search_for(self, query):
        self.type_into(SearchPageLocators.SEARCH_INPUT, query)
        self.click_element(SearchPageLocators.SEARCH_SUBMIT_BUTTON)

    def get_page_heading(self):
        return self.get_text(SearchPageLocators.WIKI_PAGE_HEADING)

    def is_no_results_message_displayed(self):
        return self.is_element_displayed(SearchPageLocators.SEARCH_NONE_FOUND_MESSAGE)
