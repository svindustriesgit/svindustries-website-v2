from selenium.webdriver.common.by import By
from .base_page import BasePage

class ContactPage(BasePage):
    NAME = (By.NAME, 'name')
    EMAIL = (By.NAME, 'email')
    MESSAGE = (By.NAME, 'message')
    SUBMIT = (By.CSS_SELECTOR, 'button[type="submit"]')

    def submit_basic_form(self, name='Test User', email='test@example.com', message='Hello'):
        self.driver.find_element(*self.NAME).send_keys(name)
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.MESSAGE).send_keys(message)
        self.driver.find_element(*self.SUBMIT).click()
