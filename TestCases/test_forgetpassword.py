import pytest 
import time 
from TestObjectModel.HomePage import Home 
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.ForgetPassword import ForgetPassword
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string

class Test_forgetpass:
    
    baseurl=ReadConfig.get_baseurl()
    
    
    def test_forgetpass(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        self.name=randomemail_string.random_name()
        self.email=randomemail_string.random_email_genrator()
        self.passw=randomemail_string.random_password()
        
        self.reg_obj=Register(self.driver)
        self.reg_obj.set_fullname(self.name)
        self.reg_obj.set_emailID(self.email)
        self.reg_obj.set_password(self.passw)
        self.reg_obj.click_register_butt()
        time.sleep(3)
        
        self.for_obj=ForgetPassword(self.driver)
        self.for_obj.click_on_forgpass()
        time.sleep(2)
        self.for_obj.click_on_regemail(self.email)
        time.sleep(1)
        self.for_obj.clickon_new_password(self.passw+"23@#")
        time.sleep(2)
        self.for_obj.clickon_confirm_newpass(self.passw+"23@#")
        time.sleep(1)
        self.for_obj.clickon_updatepas_butt()
        time.sleep(2)
        
        self.message=self.for_obj.confirm()
        assert self.message=="Password updated successfully"
        time.sleep(2)
        
        
        
        
        
    
    