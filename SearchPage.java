package pages;

import locators.Locators;
import org.openqa.selenium.WebDriver;

public class SearchPage extends BasePage {
    public SearchPage(WebDriver driver) {
        super(driver);
    }

    public void searchFor(String query) {
        typeInto(Locators.SearchPage.SEARCH_INPUT, query);
        clickElement(Locators.SearchPage.SEARCH_SUBMIT_BUTTON);
    }

    public String getPageHeading() {
        return getElementText(Locators.SearchPage.WIKI_PAGE_HEADING);
    }
}
