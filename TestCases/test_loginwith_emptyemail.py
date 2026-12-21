#Negative Test Cases 

# login with valid email and wrong password
import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.wrongcredloginPage import Wrong_Cred
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string

class Test_wronEmail:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    passw=ReadConfig.get_password()
    
    
    
    def test_wrongEmail(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        
        login_obj=LoginPage(self.driver)
        time.sleep(1)
        login_obj.set_password(self.passw)
        time.sleep(1)
        login_obj.click_login()
        time.sleep(2)
        
        wron_obj=Wrong_Cred(self.driver)
        self.mess=wron_obj.confirm_empty_email()
        time.sleep(2)
        assert self.mess=="Email is required"
        
        
        
        


