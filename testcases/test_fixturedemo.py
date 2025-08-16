import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture(scope="module")
def launchBrowser():
    global driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield
    driver.quit()

@pytest.fixture(scope="class")
def launchBrowserclass(request):
    request.cls.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield
    request.cls.driver.quit()


def test_printUrl(launchBrowser):
    driver.get("https://demo.automationtesting.in/")


def test_printUrl2(launchBrowser):
    print(driver.current_url)

@pytest.mark.usefixtures("launchBrowserclass")
class Test_launch:
    def test_enterurl(self):
        self.driver.get("https://demo.automationtesting.in/")
