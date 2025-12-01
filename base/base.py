import datetime
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class Base():
    def __init__(self, driver):
        self.driver = driver

    def get_current_url(self):
        get_url = self.driver.current_url
        print(f'Current URL is {get_url}')

    def make_screenshot(self, test_name, button):
        if button:
            WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable((By.XPATH, button))
            )
        now_date = datetime.datetime.now().strftime("%Y.%m.%d_%H-%M-%S")
        name_screenshot = f'screenshot_{test_name}_{now_date}.png'
        self.driver.save_screenshot(
            'C:\\vroUiSelenium\\screenshots\\' + name_screenshot) # directory in the project
        print('Screenshot saved')