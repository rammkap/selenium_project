from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\invalid_files\\yara_rule3.txt'
nick = 'test4 - no file'
text = 'custom text'
testname = 'test_4_no_file'


def test_4_no_file(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.button_error_ok
    yara.click_button_add()
    yara.input_field_nickname(nick)
    yara.clean_field_description()
    yara.input_field_description(text)
    yara.click_button_save()
    yara.make_screenshot(testname, button)
    assert yara.get_error_text_file_field().text == 'YARA file: This field is required.'
    print(f'Error is "{yara.get_error_text_file_field().text}"')
    yara.click_button_error_ok()
    yara.click_button_cancel()




