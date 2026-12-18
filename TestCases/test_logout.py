import pytest 
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.changepassword import changepassword
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string 
from TestObjectModel.HomePage import Home
from TestObjectModel.LogoutPage import Logout
from TestObjectModel.loginpage import LoginPage
from Utilities.customLogger import LogGen
import time 

class Test_Logout:
    
    baseurl=ReadConfig.get_baseurl()
    logger=LogGen.loggen()
    
    
    def test_logout(self,setup):
        self.driver=setup 
        self.logger.info("----Browser Lunching-----")
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        self.logger.info("---Browser opened-----")
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        self.reg_obj=Register(self.driver)
        self.logger.info("---Register page opened -----")
        self.ran_name=randomemail_string.random_name()
        self.reg_obj.set_fullname(self.ran_name)
        self.ran_email=randomemail_string.random_email_genrator()
        self.reg_obj.set_emailID(self.ran_email)
        time.sleep(2)
        self.ran_pass=randomemail_string.random_password()
        self.reg_obj.set_password(self.ran_pass)
        time.sleep(2)
        self.reg_obj.click_register_butt()
        self.logger.info("---User Registered successfullly")
        time.sleep(5)
        
        
        self.login_obj=LoginPage(self.driver)
        self.logger.info("---Login page opened---")
        self.login_obj.set_email(self.ran_email)
        self.login_obj.set_password(self.ran_pass)
        self.login_obj.click_login()
        self.logger.info("---Login Done-----")
        time.sleep(2)
        self.cha_pass_obj=changepassword(self.driver)
        self.cha_pass_obj.click_on_avtar()
        time.sleep(2)
        
        self.log_obj=Logout(self.driver)
        self.log_obj.click_on_logout()
        time.sleep(2)
        self.logger.info("----user logout---")
        self.output=self.log_obj.confirm()
        
        if self.output==True :
            self.driver.quit()
            assert True 
        else :
            self.driver.quit()
            assert False 
        