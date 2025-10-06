from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    HERO = (By.CSS_SELECTOR, '.hero')
    CONTACT_LINK = (By.LINK_TEXT, 'Contact')

    def is_loaded(self):
        return len(self.driver.find_elements(*self.HERO)) > 0

    def go_to_contact(self):
        self.driver.find_element(*self.CONTACT_LINK).click()
