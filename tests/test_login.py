import unittest
import os
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from pages.login_page import LoginPage


class TestLogin(unittest.TestCase):
    def setUp(self):
        driver_path = r"C:\Users\влад\Desktop\kt\drivers\msedgedriver.exe"
        service = Service(driver_path)
        self.driver = webdriver.Edge(service=service)
        self.login_page = LoginPage(self.driver)

    def test_valid_login(self):
        # Открыть локальный HTML файл
        file_path = os.path.abspath("login.html")
        file_url = f"file:///{file_path}"
        self.login_page.open(file_url)

        print("Открыт локальный файл:", file_url)

        self.login_page.enter_username("Nikita")
        self.login_page.enter_password("12345")
        self.login_page.click_login()

        # Проверка успешного входа
        self.assertTrue(self.login_page.is_logged_in(), "Сообщение о входе не появилось")

        welcome_text = self.login_page.get_welcome_text()
        self.assertIn("Добро пожаловать", welcome_text, "Текст приветствия не совпадает")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()




