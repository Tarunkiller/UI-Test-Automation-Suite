package tests;

import org.testng.Assert;
import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;
import pages.LoginPage;
import utils.ConfigReader;

public class LoginTest extends BaseTest {

    @Test(priority = 1, groups = {"smoke", "regression"})
    public void testValidLogin() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login("standard_user", "secret_sauce");

        Assert.assertTrue(driver.getCurrentUrl().contains("/inventory.html"), "Should be redirected to inventory page");
    }

    @Test(priority = 2, groups = {"smoke", "regression"})
    public void testValidLogout() {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login("standard_user", "secret_sauce");

        pages.InventoryPage inventoryPage = new pages.InventoryPage(driver);
        inventoryPage.logout();

        Assert.assertTrue(loginPage.isLoginButtonDisplayed(), "Login button should be visible after logout");
    }

    @DataProvider(name = "invalidCredentials")
    public Object[][] getInvalidCredentials() {
        return new Object[][] {
            {"invalid_user", "secret_sauce", "Username and password do not match"},
            {"standard_user", "wrong_password", "Username and password do not match"},
            {"locked_out_user", "secret_sauce", "Sorry, this user has been locked out"}
        };
    }

    @Test(priority = 3, dataProvider = "invalidCredentials", groups = {"regression"})
    public void testInvalidLoginParameters(String username, String password, String expectedError) {
        LoginPage loginPage = new LoginPage(driver);
        loginPage.openUrl(ConfigReader.getProperty("baseUrlSauce"));
        loginPage.login(username, password);

        String errorText = loginPage.getErrorMessage();
        Assert.assertTrue(errorText.contains(expectedError), "Expected error: " + expectedError + ", but got: " + errorText);
    }
}
