from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

# length is 100 symbols due to windows restrictions, needed to set file to local directory - c:\
path = 'C:\\vroUiSelenium\\yara_files\\1AftP7Xt3f32k7KNRF7UJbNj4RvxeNxAz1WPB5LK0KhPAtpJ0cbJH8Mw5THqHKhc9uM975hJ5Z00000009999666дддддggggggd.yar'
nick = 'test11 - long file'
text = 'custom text'
no_rule = 'No YARA files imported yet'
testname = 'test_11_upload_long_file'



def test_11_upload_long_file(browser):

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



