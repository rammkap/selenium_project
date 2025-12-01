from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base import Base
from utilities.logger import Logger


class pageDashboard(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators

    button_administration = "(//button[@data-selector-id='appbar-button'])[1]"
    button_tab_YARA = "//span[contains(text(), 'YARA Rules')]"

    # Getters

    def get_button_administration(self):
        return WebDriverWait(self.driver, 30).until((EC.element_to_be_clickable((By.XPATH, self.button_administration))))

    def get_button_tab_YARA(self):
        return WebDriverWait(self.driver, 30).until((EC.element_to_be_clickable((By.XPATH, self.button_tab_YARA))))

    # Actions

    def click_button_administration(self):
        self.get_button_administration().click()
        print('Administration button clicked')

    def click_button_tab_YARA(self):
        self.get_button_tab_YARA().click()
        print('YARA rules tab clicked')

    # Methods

    def go_to_YARA_page(self):
        Logger.add_start_step(method='go_to_YARA_page')
        self.click_button_administration()
        self.click_button_tab_YARA()
        Logger.add_end_step(url=self.driver.current_url, method='go_to_YARA_page')