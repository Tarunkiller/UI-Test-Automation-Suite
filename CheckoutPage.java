package pages;

import locators.Locators;
import org.openqa.selenium.WebDriver;

public class CheckoutPage extends BasePage {
    public CheckoutPage(WebDriver driver) {
        super(driver);
    }

    public void clickCheckout() {
        clickElement(Locators.CheckoutPage.CHECKOUT_BUTTON);
    }

    public void fillCheckoutForm(String firstName, String lastName, String postalCode) {
        if (firstName != null && !firstName.isEmpty()) {
            typeInto(Locators.CheckoutPage.FIRST_NAME_FIELD, firstName);
        }
        if (lastName != null && !lastName.isEmpty()) {
            typeInto(Locators.CheckoutPage.LAST_NAME_FIELD, lastName);
        }
        if (postalCode != null && !postalCode.isEmpty()) {
            typeInto(Locators.CheckoutPage.POSTAL_CODE_FIELD, postalCode);
        }
        clickElementJs(Locators.CheckoutPage.CONTINUE_BUTTON);
    }

    public String getErrorMessage() {
        return getElementText(Locators.CheckoutPage.ERROR_MESSAGE);
    }
}
