from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base import Base
from selenium.webdriver.common.action_chains import ActionChains
from utilities.logger import Logger


class pageYARA(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    # Locators

    data_rule_name = "(//div[@data-selector-id='text'])[1]" # index 1 for a rule name
    data_description = "(//div[@data-selector-id='text'])[2]" # index 2 for a description
    button_add = "//button[@data-selector-id='toolbar-item-toolbar-item-0' and @aria-label='Add']"
    button_edit = "//button[@aria-label='Edit']"
    button_download = "//button[@aria-label='Download']"
    button_remove = "//button[@data-selector-id='toolbar-item-toolbar-item-3' and @aria-label='Remove']"
    button_browse = "//input[@type='file']"
    field_nickname = "//input[@placeholder='Type name...']"
    field_description = "//textarea[@placeholder='Enter...']"
    button_save = "//button[@aria-label='Save']"
    checkbox_rule = "//div[@data-selector-id='grid-row-cell grid-checkbox-cell' and @tabindex = '-1']"
    button_remove_yes = "//button[@aria-label='Yes']"
    button_error_ok = "//button[@aria-label='OK']"
    error_text_file_ext = "//span[contains(@data-selector-id, 'text') and contains(text(), 'YARA file: Wrong file extension.')]"
    error_text_file_field = "//span[contains(@data-selector-id, 'text') and contains(text(), 'YARA file: This field is required.')]"
    icon_error_name = "//span[@data-selector-id='statusicon']"
    error_text_name_field = "//span[@data-selector-id='hidden-alert-field-error' and contains(text(), 'This field is required')]"
    error_text_name_field_length = "//span[@data-selector-id='hidden-alert-field-error' and contains(text(), 'Text length must be less than 128')]"
    error_text_description_length = "//span[@data-selector-id='hidden-alert-field-error' and contains(text(), 'Text length must be less than 1024')]"
    error_text_name_symbols = "//span[@data-selector-id='hidden-alert-field-error' and contains(text(), 'Symbols * : / \\ ?')]"
    button_cancel = "//button[@aria-label='Cancel']"
    section_preview = "//textarea[@placeholder='No file loaded']"

    # Getters

    def get_button_add(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_add))))

    def get_button_edit(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_edit))))

    def get_button_download(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_download))))

    def get_button_remove(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_remove))))

    def get_button_browse(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.presence_of_element_located((By.XPATH, self.button_browse))))

    def get_field_nickname(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.field_nickname))))

    def get_field_description(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.field_description))))

    def get_button_save(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_save))))

    def get_checkbox_rule(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.checkbox_rule))))

    def get_button_remove_yes(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_remove_yes))))

    def get_button_error_ok(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.element_to_be_clickable((By.XPATH, self.button_error_ok))))

    def get_error_text_file_ext(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_file_ext))))

    def get_error_text_file_field(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_file_field))))

    def get_icon_error_name(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.icon_error_name))))

    def get_error_text_name_field(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_name_field))))

    def get_error_text_name_field_length(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_name_field_length))))

    def get_error_text_description_length(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_description_length))))

    def get_button_cancel(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.button_cancel))))

    def get_error_text_name_symbols(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.error_text_name_symbols))))

    def get_section_preview(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.section_preview))))

    def get_data_rule_name(self, expected_text=None, timeout=30):
        locator = (By.XPATH, self.data_rule_name)
        if expected_text is not None:
            WebDriverWait(self.driver, timeout).until(
                EC.text_to_be_present_in_element(locator, expected_text)
            )
        rule_data = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
        return rule_data.text

    def get_data_description(self):
        return WebDriverWait(self.driver, 30).until(
            (EC.visibility_of_element_located((By.XPATH, self.data_description)))).text

    # Actions

    def click_button_add(self):
        self.get_button_add().click()
        print('"Add" button clicked')

    def click_button_edit(self):
        self.get_button_edit().click()
        print('"Edit" button clicked')

    def click_button_download(self):
        self.get_button_download().click()
        print('"Download" button clicked')

    def click_button_remove(self):
        self.get_button_remove().click()
        print('"Remove" button clicked')

    def upload_yara(self, yara_path):
        self.get_button_browse().send_keys(yara_path)
        print('YARA rule file uploaded from local OS')

    def input_field_nickname(self, nickname):
        self.get_field_nickname().send_keys(nickname)
        print(f'Nickname "{nickname}" entered')

    def clean_field_description(self):
        self.get_field_description().send_keys(Keys.CONTROL + 'A')
        self.get_field_description().send_keys(Keys.BACKSPACE)
        print('Description field cleared')

    def clean_field_nickname(self):
        self.get_field_nickname().send_keys(Keys.CONTROL + 'A')
        self.get_field_nickname().send_keys(Keys.BACKSPACE)
        print('Nickname field cleared')

    def input_field_description(self, description):
        self.get_field_description().send_keys(description)
        print(f'Description "{description}" entered')

    def click_button_save(self):
        self.get_button_save().click()
        print('"Save" button clicked')

    def click_checkbox_rule(self):
        self.get_checkbox_rule().click()
        print('Rule checkbox clicked')

    def click_button_remove_yes(self):
        self.get_button_remove_yes().click()
        print('"Remove - Yes" button clicked')

    def click_button_error_ok(self):
        Logger.add_start_step(method='click_button_error_ok')
        self.get_button_error_ok().click()
        print('"Ok" button clicked')
        Logger.add_end_step(url=self.driver.current_url, method='click_button_error_ok')


    def move_to_nickname_field(self):
        nickname = self.get_error_text_name_field()
        actions = ActionChains(self.driver)
        actions.move_to_element(nickname).perform()
        print('Moved to "Nickname" field')

    def click_button_cancel(self):
        Logger.add_start_step(method='click_button_cancel')
        self.get_button_cancel().click()
        print('"Cancel" button clicked')
        Logger.add_end_step(url=self.driver.current_url, method='click_button_cancel')


    # Methods

    def save_rule(self, yara_path, nickname, description, test_name, button):
        Logger.add_start_step(method='save_rule')
        self.click_button_add()
        self.upload_yara(yara_path)
        self.input_field_nickname(nickname)
        self.clean_field_description()
        self.input_field_description(description)
        self.click_button_save()
        self.make_screenshot(test_name, button)
        Logger.add_end_step(url=self.driver.current_url, method='save_rule')

    def remove_rule(self):
        Logger.add_start_step(method='remove_rule')
        self.click_checkbox_rule()
        self.click_button_remove()
        self.click_button_remove_yes()
        Logger.add_end_step(url=self.driver.current_url, method='remove_rule')

