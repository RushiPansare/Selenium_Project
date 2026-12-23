
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from pytest_metadata.plugin import metadata_key
import os

@pytest.fixture()
def setup(browser):
    if browser == "edge":
        driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
        print("Edge Browser Launching")
    

    elif browser == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
        print("Firefox browser launching")

    else:
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
        print("Chrome browser launching.....")
    yield driver   #it is returning driver also 
    driver.quit()       
        
     
 



# Below are predefined methods used to run browsers through command-line arguments

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


################### Pytest HTML Reports ###############################

# It is a hook for adding Environment info to HTML Report
def pytest_configure(config):
   config.stash[metadata_key]['Project_Name'] = 'FruitStore'
   config.stash[metadata_key]['Module_Name'] = 'Register_Page'
   config.stash[metadata_key]['Tester'] = 'Rushi'

    # Specifying report folder location and saving report with timestamp
   config.option.htmlpath = os.path.abspath(os.curdir) + "\\reports\\" + datetime.now().strftime("%d-%m-%Y %H-%M-%S") + ".html"
