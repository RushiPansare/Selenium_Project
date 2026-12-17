from selenium import webdriver
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.HomePage import Home 
from Utilities.customLogger import LogGen
from Utilities.readProperties import ReadConfig
import pytest
import os 
import time 


class Test_Login:
    logger=LogGen.loggen()
    
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    baseurl=ReadConfig.get_baseurl()
    
    @pytest.mark.sanity
    def test_login(self,setup):
        self.driver=setup
        self.logger.info("----Application Launched-----")
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        self.logger.info("---click on login button-----")
        self.login_home=Home(self.driver)
        self.login_home.click_login_button()
        time.sleep(2)
        self.logger.info("----Entering all login credentails----")
        self.loginpageobj=LoginPage(self.driver)
        self.loginpageobj.set_email(self.email)
        self.loginpageobj.set_password(self.password)
        self.loginpageobj.click_login()
        self.logger.info("----User logined successfully -----")
        time.sleep(3)
        
        self.confirm=self.loginpageobj.login_confirm()
        
        if self.confirm=="Fresh Fruits":
            self.driver.quit()
            assert True ,"Login successful"
        else:
            self.driver.quit()
            assert False 
        

