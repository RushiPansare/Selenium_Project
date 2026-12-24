# 
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException

from TestObjectModel.loginpage import LoginPage
from TestObjectModel.HomePage import Home
from Utilities.customLogger import LogGen
from Utilities.readProperties import ReadConfig
from Utilities.ReadJson import ReadJson

import pytest
import os
import time


class Test_Login:

    logger = LogGen.loggen()

    baseurl = ReadConfig.get_baseurl()
    test_data = ReadJson.read_json_data()

    @pytest.mark.sanity
    @pytest.mark.parametrize("data", test_data, ids=[ "TC01_Valid_Credentials",
                                                     "TC02_Wrong_Password",
                                                     "TC03_Invalid_Username",
                                                     "TC04_Invalid_Username_Password",
                                                     "TC05_Empty_Password",
                                                     "TC06_Empty_Username"])

    def test_login(self, setup, data):

        self.driver = setup

        self.logger.info("----Application Launched-----")

        self.driver.get(self.baseurl)
        self.driver.maximize_window()

        time.sleep(2)

        self.logger.info("---Click on login button-----")

        self.login_home = Home(self.driver)
        self.login_home.click_login_button()

        time.sleep(2)

        self.logger.info("----Entering login credentials----")

        self.loginpageobj = LoginPage(self.driver)

        self.loginpageobj.set_email(data["username"])
        self.loginpageobj.set_password(data["password"])

        self.logger.info("Username: " + data["username"])
        self.logger.info("Entering password")

        self.loginpageobj.click_login()

        time.sleep(3)

        self.logger.info("----Checking login result----")

        try:
            self.confirm = self.loginpageobj.login_confirm()

        except (NoSuchElementException, TimeoutException):
            self.confirm = ""

        if data["expected"] == "success":

            if self.confirm == "Fresh Fruits":

                self.logger.info("----Login successful----")
                assert True, "Login successful"

            else:

                self.logger.error("----Login failed----")
                assert False, "Valid login credentials were rejected"

        else:

            if self.confirm != "Fresh Fruits":

                self.logger.info("----Invalid login rejected----")
                assert True, "Invalid login rejected"

            else:

                self.logger.error("----Invalid credentials accepted----")
                assert False, "Invalid credentials should not login"
