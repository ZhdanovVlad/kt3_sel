from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.login_button = (By.XPATH, "//button[@type='submit']")
        self.welcome_message = (By.ID, "message")
        self.welcome_user = (By.ID, "user")

    def open(self, url):
        self.driver.get(url)

    def enter_username(self, username):
        field = self.wait.until(EC.visibility_of_element_located(self.username_input))
        field.send_keys(username)

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.password_input))
        field.send_keys(password)

    def click_login(self):
        button = self.wait.until(EC.element_to_be_clickable(self.login_button))
        button.click()

    def get_welcome_text(self):
        element = self.wait.until(EC.visibility_of_element_located(self.welcome_message))
        return element.text.strip()

    def is_logged_in(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.welcome_message))
            return True
        except:
            return False



