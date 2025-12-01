from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\invalid_files\\yara_rule3.txt'
nick = 'test3 - .txt file'
text = 'custom text'
testname = 'test_3_upload_invalid_file'


def test_3_upload_invalid_file(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.button_error_ok
    yara.save_rule(path,nick,text,testname,button)
    assert yara.get_error_text_file_ext().text == 'YARA file: Wrong file extension.'
    print(f'Error is "{yara.get_error_text_file_ext().text}"')
    yara.click_button_error_ok()
    yara.click_button_cancel()




