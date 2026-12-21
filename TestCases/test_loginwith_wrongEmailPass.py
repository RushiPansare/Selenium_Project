# login with valid email and wrong password
import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.wrongcredloginPage import Wrong_Cred
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string

class Test_wronEmail:
    
    baseurl=ReadConfig.get_baseurl()
    name=randomemail_string.random_name()
    email=randomemail_string.random_email_genrator()
    passw=randomemail_string.random_password()
    
    
    
    def test_wrongEmail(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        
        self.reg_obj=Register(self.driver)
        self.reg_obj.set_fullname(self.name)
        self.reg_obj.set_emailID(self.email)
        self.reg_obj.set_password(self.passw)     #login with invalid email and valid pass
        time.sleep(1)
        self.reg_obj.click_register_butt()
        time.sleep(4)
        
        login_obj=LoginPage(self.driver)
        time.sleep(1)
        login_obj.set_email(self.email+"heey")
        time.sleep(1)
        login_obj.set_password(self.passw+"juuh")
        time.sleep(1)
        login_obj.click_login()
        time.sleep(2)
        
        wron_obj=Wrong_Cred(self.driver)
        self.mess=wron_obj.confirm_wrongpass_email()
        time.sleep(2)
        assert self.mess==True 
        
        
        
        


