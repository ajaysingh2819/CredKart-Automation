from selenium import webdriver
import pytest
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions


def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def browser_setup(request):
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--disable-notifications")
        driver = webdriver.Chrome(options=chrome_options)
    elif browser == "firefox":
        firefox_options = FirefoxOptions()
        firefox_options.set_preference("dom.webnotifications.enabled", False)
        driver = webdriver.Firefox(options=firefox_options)
    elif browser == "edge":
        edge_options = EdgeOptions()
        edge_options.add_argument("--disable-notifications")
        driver = webdriver.Edge(options=edge_options)
    elif browser == "headless":
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--headless")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--disable-notifications")
        driver = webdriver.Chrome(options=chrome_options)

    driver.maximize_window()
    driver.implicitly_wait(5)

    request.cls.driver = driver
    yield driver
    driver.quit()




def pytest_metadata(metadata):
    metadata["Project Name "] = "Credkart Automation"
    metadata["Environment"] = "QA Environment"
    metadata["Tester Name"] = "Credence"
    del metadata["Platform"]