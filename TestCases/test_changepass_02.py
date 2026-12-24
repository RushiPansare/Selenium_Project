import pytest
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.changepassword import changepassword
from Utilities.ReadJson import ReadJson
from Utilities.readProperties import ReadConfig


class Test_Changepass:
    
    baseurl=ReadConfig.get_baseurl()
    test_data=ReadJson.read_changepassword_json()
    
    @pytest.mark.parametrize("data",test_data,ids=["Tc_01: Changing password by puting invalid exist password",
                                                   "Tc_02: Changing password by putting mismatch new & confirm pass",
                                                   "Tc_03: Changing password by leaving empty exist pass feild",
                        
                                                   "Tc_04: Changing password by leaving empty confirm new pass feild"])
    def test_changepassword(self,data,setup):
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(2)
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(data["email"])
        self.login_obj.set_password(data["password"])
        self.login_obj.click_login()
        time.sleep(2)
        
        self.change_pass_obj=changepassword(self.driver)
        self.change_pass_obj.click_on_avtar()
        time.sleep(1)
        self.change_pass_obj.click_on_changepass()
        time.sleep(2)
        self.change_pass_obj.enter_existing_pass(data["existing_pass"])
        time.sleep(1)
        self.change_pass_obj.enter_new_pass(data["new_pass"])
        time.sleep(2)
        self.change_pass_obj.enter_confirm_pass(data["confirm_pass"])
        time.sleep(2)
        self.change_pass_obj.click_changepass()
        time.sleep(4)
        
        self.mess=self.change_pass_obj.verify_pass_change()
        
        if data["expected"]=="Success":
            
            if self.mess==True:
                assert True 
            else :
                assert False
        else :
            if self.mess!=True:
                assert True 
            else :
                assert False 
        
        
    
    