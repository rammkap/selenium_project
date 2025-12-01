from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
nick = ''
text = 'custom text'
testname = 'test_5_no_name'


def test_5_no_name(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.error_text_name_field
    yara.save_rule(path,nick,text,testname,button)
    assert yara.get_error_text_name_field().text == 'Nickname: This field is required'
    print(f'Error is "{yara.get_error_text_name_field().text}"')
    yara.click_button_cancel()




