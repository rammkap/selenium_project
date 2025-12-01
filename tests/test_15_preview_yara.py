from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule1.yara'
nick = 'test_15_preview_yara'
text = 'custom text'
testname = 'test_15_preview_yara'



def test_15_preview_yara(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)
    button = yara.button_save
    yara.click_button_add()
    yara.upload_yara(path)
    with open(path, 'r', encoding='utf-8') as f:
        file_content = f.read()
    assert yara.get_section_preview().text == file_content
    print('Preview is correct')
    yara.make_screenshot(testname, button)
    yara.click_button_cancel()



