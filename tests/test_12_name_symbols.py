from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
# symbols = ['*', ':', '/', '\\', '?', '"', '<', '>', '|']
symbols = '*:/\\?"<>|'
testname = 'test_12_name_symbols'


def test_12_name_symbols(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.error_text_name_symbols
    yara.click_button_add()
    yara.upload_yara(path)
    for i in symbols:
        print(f'Set nickname with symbol "{i}"')
        yara.input_field_nickname(i)
        yara.click_button_save()
        yara.make_screenshot(testname, button)
        assert yara.get_error_text_name_symbols().text == 'Nickname: Symbols * : / \\ ? " < > | and leading or trailing spaces are not allowed.'
        print(f'Error is "{yara.get_error_text_name_symbols().text}"')
        yara.clean_field_nickname()
    yara.click_button_cancel()




