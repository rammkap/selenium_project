from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
nick = 'a'
text = 'custom text'
testname = 'test_7_name129'


def test_7_name129(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.error_text_name_field_length
    yara.save_rule(path,nick*129,text,testname,button)
    assert yara.get_error_text_name_field_length().text == 'Nickname: Text length must be less than 128'
    print(f'Error is "{yara.get_error_text_name_field_length().text}"')
    yara.click_button_cancel()




