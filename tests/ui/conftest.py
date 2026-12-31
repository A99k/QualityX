import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()

    # Keep browser visible while learning
    # Later we will enable headless mode for CI/CD.

    browser = webdriver.Chrome(options=options)

    browser.maximize_window()

    yield browser

    browser.quit()
