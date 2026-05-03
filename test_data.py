class TestData:
    # SauceDemo Credentials
    VALID_USER = "standard_user"
    LOCKED_OUT_USER = "locked_out_user"
    VALID_PASSWORD = "secret_sauce"
    INVALID_USER = "invalid_user"
    INVALID_PASSWORD = "wrong_password"

    # Form Validation Error Messages
    LOGIN_ERROR_LOCKED = "Epic sadface: Sorry, this user has been locked out."
    LOGIN_ERROR_MISMATCH = "Epic sadface: Username and password do not match any user in this service"
    CHECKOUT_ERROR_FIRSTNAME = "Error: First Name is required"
    CHECKOUT_ERROR_LASTNAME = "Error: Last Name is required"
    CHECKOUT_ERROR_POSTALCODE = "Error: Postal Code is required"

    # Search Queries
    VALID_SEARCH_QUERY = "Python (programming language)"
    INVALID_SEARCH_QUERY = "XyZ123 NonExistentQueryTermForTesting"
