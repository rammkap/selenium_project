from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
nick = 'test2 - .yara file'
text = 'custom text'
no_rule = 'No YARA files imported yet'
testname = 'test_2_upload_yara_file'


def test_2_upload_yara_file(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)

    no_rule_text = yara.get_data_rule_name(no_rule)

    button = yara.button_add
    yara.save_rule(path,nick,text,testname,button)

    rule_text = yara.get_data_rule_name(nick)

    assert no_rule_text != rule_text
    print('New data appeared after saving the rule')

    yara.remove_rule()

    assert no_rule_text == yara.get_data_rule_name(no_rule)
    print(f'There is "{no_rule}" text')



