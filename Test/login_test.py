import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()


valid_credentials = [
    ("sujasurya563@gmail.com", "#Dhanush2005")
]


@pytest.mark.parametrize("email,password", valid_credentials)
def test_valid_login(driver, email, password):

    login = LoginPage(driver)

    login.open()

    login.enter_email(email)
    login.click_continue()

    login.enter_password(password)
    login.click_login()

    try:
        WebDriverWait(driver, 10).until(
            lambda d: d.current_url != LoginPage.LOGIN_URL
        )
    except:
        pass

    current = login.current_url()

    assert current != LoginPage.LOGIN_URL, \
        f"Login failed for {email}\nCurrent URL : {current}"


invalid_emails = [
    "abcd",
    "abc12@",
    "@gmail.com",
    "abcde.com",
    "abcdfgh"
]


@pytest.mark.parametrize("email", invalid_emails)
def test_invalid_email(driver, email):

    login = LoginPage(driver)

    login.open()

    login.enter_email(email)
    login.click_continue()

    assert login.email_is_valid() is False

    print(login.email_validation())


def test_login_page_url(driver):

    login = LoginPage(driver)

    login.open()

    assert login.current_url() == LoginPage.LOGIN_URL