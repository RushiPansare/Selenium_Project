import pytest 
import time 
from Utilities.readProperties import ReadConfig 
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.HomePage import Home
from Utilities import randomemail_string 
from TestObjectModel.changepassword import changepassword
from Utilities.customLogger import LogGen

class Test_ChangePass:
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    logger=LogGen.loggen()
    def test_passchange(self,setup):
        self.driver=setup 
        self.logger.info("---Browser Launching ---")
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        self.logger.info("--Browser opened --")
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        self.logger.info("---Register page opened---")
        self.rege_obj=Register(self.driver)
        self.ran_email=randomemail_string.random_email_genrator()
        self.ran_pass=randomemail_string.random_password()
        self.ran_name=randomemail_string.random_name()
        self.logger.info("---Entering register details---")
        self.rege_obj.set_fullname(self.ran_name)
        self.rege_obj.set_emailID(self.ran_email)
        self.rege_obj.set_password(self.ran_pass)
        time.sleep(2)
        self.rege_obj.click_register_butt()
        self.logger.info("---Regsiter Done---")
    
        time.sleep(3)
        self.logger.info("--Login start ---")
        self.login_obj=LoginPage(self.driver)
        time.sleep(2)
        self.login_obj.set_email(self.ran_email)
        self.login_obj.set_password(self.ran_pass)
        self.login_obj.click_login()
        self.logger.info("---Loigin Done ----")
        time.sleep(2)
        
        self.pass_obj=changepassword(self.driver)
        self.pass_obj.click_on_avtar()
        time.sleep(2)
        self.pass_obj.click_on_changepass()
        time.sleep(2)
        self.pass_obj.enter_existing_pass(self.ran_pass)
        
        
        self.ran_new_pass=randomemail_string.random_new_password()
        self.pass_obj.enter_new_pass(self.ran_new_pass)
        self.pass_obj.enter_confirm_pass(self.ran_new_pass)
        self.pass_obj.click_changepass()
        self.logger.info("---User has changed his password----")
        time.sleep(3)
        
        self.confirm=self.pass_obj.verify_pass_change()
        if self.confirm==True :
            self.driver.quit()
            assert True 
        else :
            self.driver.quit()
            assert False 
        
        
        