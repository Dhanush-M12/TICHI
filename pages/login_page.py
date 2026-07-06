from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    LOGIN_URL = "https://tichi-app-webapp-stage.web.app/login"

    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.LOGIN_URL)

    def enter_email(self, email):
        self.wait.until(
            EC.visibility_of_element_located(self.EMAIL)
        ).clear()

        self.driver.find_element(*self.EMAIL).send_keys(email)

    def click_continue(self):
        self.driver.find_element(*self.SUBMIT).click()

    def enter_password(self, password):
        self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        ).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.SUBMIT).click()

    def current_url(self):
        return self.driver.current_url

    def email_validation(self):
        element = self.driver.find_element(*self.EMAIL)

        return self.driver.execute_script(
            "return arguments[0].validationMessage;", element
        )

    def email_is_valid(self):
        element = self.driver.find_element(*self.EMAIL)

        return self.driver.execute_script(
            "return arguments[0].checkValidity();", element
        )