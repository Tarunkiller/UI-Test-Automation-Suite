package pages;

import locators.Locators;
import org.openqa.selenium.WebDriver;

public class LoginPage extends BasePage {
    public LoginPage(WebDriver driver) {
        super(driver);
    }

    public void login(String username, String password) {
        typeInto(Locators.LoginPage.USERNAME_FIELD, username);
        typeInto(Locators.LoginPage.PASSWORD_FIELD, password);
        clickElement(Locators.LoginPage.LOGIN_BUTTON);
    }

    public String getErrorMessage() {
        return getElementText(Locators.LoginPage.ERROR_MESSAGE);
    }

    public boolean isLoginButtonDisplayed() {
        return isElementPresent(Locators.LoginPage.LOGIN_BUTTON);
    }
}
