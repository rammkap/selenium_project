from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar'
nick = 'test10 - description 1024'
text = 'a'
no_rule = 'No YARA files imported yet'
testname = 'test_10_description1024'



def test_10_description1024(browser):

    driver = browser

    login = pageLogin(driver)
    login.perform_authorization()

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page()

    yara = pageYARA(driver)

    no_rule_text = yara.get_data_rule_name(no_rule)

    button = yara.button_add
    yara.save_rule(path,nick,text*1024,testname,button)

    assert text*1024 == yara.get_data_description()
    print('Rule has an expected description')

    yara.remove_rule()

    assert no_rule_text == yara.get_data_rule_name(no_rule)
    print(f'There is "{no_rule}" text')



