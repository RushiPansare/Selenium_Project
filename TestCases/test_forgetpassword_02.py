#Verify whether user can able to genrate new password by putting mismatch new password and confirm pass

import pytest 
from TestObjectModel.HomePage import Home
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.ForgetPassword import ForgetPassword
from Utilities.readProperties import ReadConfig
import time 

class Test_Mismatch_Pass:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    
    def test_MismatchPass(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(2)
        self.for_pas=ForgetPassword(self.driver)
        self.for_pas.click_on_forgpass()
        time.sleep(2)
        self.for_pas.click_on_regemail(self.email)
        self.for_pas.clickon_new_password(self.password+"678")
        self.for_pas.clickon_confirm_newpass(self.password+"890")
        time.sleep(2)
        
        self.for_pas.clickon_updatepas_butt()
        time.sleep(2)
        self.mess=self.for_pas.confirm_mismatch_pass()
        assert self.mess=="New password and confirm password do not match"