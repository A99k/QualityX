import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


def login(driver, username, password):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)

    username_field = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )

    password_field = driver.find_element(
        By.ID, "password"
    )

    username_field.send_keys(username)
    password_field.send_keys(password)

    driver.find_element(
        By.ID, "login-button"
    ).click()


def test_valid_login(driver):
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

    products = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "title")
        )
    )

    assert products.text == "Products"


def test_invalid_password(driver):
    login(driver, "standard_user", "wrong_password")

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "Username and password do not match" in error.text


def test_empty_credentials(driver):
    login(driver, "", "")

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "Username is required" in error.text


def test_locked_user(driver):
    login(driver, "locked_out_user", "secret_sauce")

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "locked out" in error.text.lower()
