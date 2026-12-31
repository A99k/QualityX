from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


def test_valid_login(driver):

    login_page = LoginPage(driver)

    login_page.login("standard_user", "secret_sauce")

    products = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "title")
        )
    )

    assert products.text == "Products"


def test_invalid_password(driver):

    login_page = LoginPage(driver)

    login_page.login("standard_user", "wrong_password")

    error = login_page.get_error_message()

    assert "Username and password do not match" in error


def test_empty_credentials(driver):

    login_page = LoginPage(driver)

    login_page.login("", "")

    error = login_page.get_error_message()

    assert "Username is required" in error


def test_locked_user(driver):

    login_page = LoginPage(driver)

    login_page.login("locked_out_user", "secret_sauce")

    error = login_page.get_error_message()

    assert "locked out" in error.lower()
