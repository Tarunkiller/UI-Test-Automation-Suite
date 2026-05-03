package tests;

import org.testng.Assert;
import org.testng.annotations.Test;
import pages.SearchPage;
import utils.ConfigReader;

public class SearchTest extends BaseTest {

    @Test(groups = {"smoke", "regression"})
    public void testValidSearchQuery() {
        SearchPage searchPage = new SearchPage(driver);
        searchPage.openUrl(ConfigReader.getProperty("baseUrlSearch"));

        searchPage.searchFor("Java (programming language)");
        Assert.assertTrue(driver.getTitle().contains("Java") || searchPage.getPageHeading().contains("Java"), "Heading or title should match search term");
    }

    @Test(groups = {"regression"})
    public void testInvalidSearchQuery() {
        SearchPage searchPage = new SearchPage(driver);
        searchPage.openUrl(ConfigReader.getProperty("baseUrlSearch"));

        searchPage.searchFor("XyZ123 NonExistentQueryTermForTesting");
        String heading = searchPage.getPageHeading();

        Assert.assertTrue(heading.contains("Search results") || heading.contains("No results") || heading.contains("Search"), 
            "Should handle invalid search elegantly with a search results or no results fallback heading");
    }
}
