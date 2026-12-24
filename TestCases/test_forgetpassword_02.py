#Verify whether user can able to genrate new password by putting mismatch new password and confirm pass

import pytest 
from TestObjectModel.HomePage import Home
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.ForgetPassword import ForgetPassword
from Utilities.readProperties import ReadConfig
from Utilities.ReadJson import ReadJson
import time 

class Test_Mismatch_Pass:
    
    baseurl=ReadConfig.get_baseurl()
    test_data=ReadJson.read_password_json()
    
    @pytest.mark.parametrize("data",test_data,ids=["Tc_01: Change password without reg_emial",
                                                   "Tc_02: Change password without new_pass",
                                                   "Tc_03: Change password without confirm pass",
                                                   "Tc_04: Change password mismatch new_pass & confirm pass"])
    def test_forgetpass(self,setup,data):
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
        self.for_pas.click_on_regemail(data["reg_email"])
        self.for_pas.clickon_new_password(data["new_pass"])
        self.for_pas.clickon_confirm_newpass(data["conf_pass"])
        time.sleep(2)
        
        self.for_pas.clickon_updatepas_butt()
        time.sleep(2)
        self.mess=self.for_pas.confirm()
        
        if data["expected"]=="Success":
            
            if self.mess=="Password updated successfully":
                assert True 
            else:
                assert False 
        else :
            if self.mess!="Password updated successfully":
                assert True 
            else:
                assert False 
            
            
        