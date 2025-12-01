from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
nick = 'test_9_description1025'
text = 'a'
testname = 'test_9_description1025'


def test_9_description1025(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.error_text_description_length
    yara.save_rule(path,nick,text*1025,testname,button)
    assert yara.get_error_text_description_length().text == 'Description: Text length must be less than 1024'
    print(f'Error is "{yara.get_error_text_description_length().text}"')
    yara.click_button_cancel()




