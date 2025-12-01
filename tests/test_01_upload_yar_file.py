from pages.page_dashboard import pageDashboard
from pages.page_login import pageLogin
from pages.page_yara import pageYARA

path = 'C:\\vroUiSelenium\\yara_files\\yara_rule2.yar' # path to the file
nick = 'test1 - .yar file' # rule name we set
text = 'custom text' # rule description we set
no_rule = 'No YARA files imported yet' # text when there are no any rules added
testname = 'test_1_upload_yar_file' # name of test to name a screenshot



def test_1_upload_yar_file(browser):

    driver = browser # conftest file function

    login = pageLogin(driver)
    login.perform_authorization() # perform log in

    open_yara = pageDashboard(driver)
    open_yara.go_to_YARA_page() # perform moving from Dashboards page to YARA rules page

    yara = pageYARA(driver)

    no_rule_text = yara.get_data_rule_name(no_rule) # save confirmation there are no any rules yet

    button = yara.button_add # save mark for screenshot (module Base)
    yara.save_rule(path,nick,text,testname,button) # perform rule saving

    rule_text = yara.get_data_rule_name(nick) # save confirmation rule added

    assert no_rule_text != rule_text
    print('New data appeared after saving the rule')

    yara.remove_rule() # perform rule removing

    assert no_rule_text == yara.get_data_rule_name(no_rule)
    print(f'There is "{no_rule}" text')



