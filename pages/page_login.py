from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from base.base import Base
from utilities.logger import Logger


class pageLogin(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    username = '' # set existing username
    password = '' # set existing password

    # Locators

    username_field = "//input[@placeholder='Username']"
    password_field = "//input[@placeholder='Password']"
    button_sign_in = "//button[@aria-label='Sign in']"

    # Getters

    def get_username_field(self):
        return WebDriverWait(self.driver, 30).until((EC.element_to_be_clickable((By.XPATH, self.username_field))))

    def get_password_field(self):
        return WebDriverWait(self.driver, 30).until((EC.element_to_be_clickable((By.XPATH, self.password_field))))

    def get_button_sign_in(self):
        return WebDriverWait(self.driver, 30).until((EC.element_to_be_clickable((By.XPATH, self.button_sign_in))))

    # Actions

    def input_username_field(self, user):
        self.get_username_field().send_keys(user)
        print(f'Username "{self.username}" entered')

    def input_password_field(self, passw):
        self.get_password_field().send_keys(passw)
        print(f'Password "{self.password}" entered')

    def click_button_sign_in(self):
        self.get_button_sign_in().click()
        print('"Sign in" button clicked')

    # Methods

    def perform_authorization(self):
        Logger.add_start_step(method='perform_authorization')
        self.get_current_url()
        self.input_username_field(self.username)
        self.input_password_field(self.password)
        self.click_button_sign_in()
        Logger.add_end_step(url=self.driver.current_url, method='perform_authorization')