import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def browser():
    print('Test case started')

    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    options.add_argument("--guest")
    # options.add_argument('--ignore-certificate-errors') # use if server has an untrusted certificate
    driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))

    url = '' # use URL in the 'https://server:9898/' format

    driver.get(url)
    driver.maximize_window()

    yield driver

    driver.quit()

    print('Test case finished')