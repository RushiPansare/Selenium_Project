import pytest 
import time 
from TestObjectModel.Edituserdetails import Editdetails
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.HomePage import Home
from TestObjectModel.RegistrationPage import Register
from Utilities import randomemail_string
from Utilities.readProperties import ReadConfig 
from TestObjectModel.changepassword import changepassword


class Test_edit:
    
    baseurl=ReadConfig.get_baseurl()
    
    
    def test_edit(self,setup):
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        
        self.reg_obj=Register(self.driver)
        self.ran_name=randomemail_string.random_name()
        self.reg_obj.set_fullname(self.ran_name)
        
        self.ran_email=randomemail_string.random_email_genrator()
        self.reg_obj.set_emailID(self.ran_email)
        self.ran_pass=randomemail_string.random_password()
        self.reg_obj.set_password(self.ran_pass)
        
        self.reg_obj.click_register_butt()
        time.sleep(2)
        
        self.login_obj=LoginPage(self.driver)
        time.sleep(1)
        self.login_obj.set_email(self.ran_email)
        self.login_obj.set_password(self.ran_pass)
        self.login_obj.click_login()
        time.sleep(2)
        
        self.ch_pass_obj=changepassword(self.driver)
        self.ch_pass_obj.click_on_avtar()
        time.sleep(2)
        
        self.edit_obj=Editdetails(self.driver)
        self.edit_obj.click_on_editdet()
        time.sleep(3)
        self.edit_obj.edit_name_clear()
        time.sleep(3)
        self.edit_obj.edit_name_enter(self.ran_name+"san")
        self.edit_obj.click_on_save_changes()
        time.sleep(2)
        self.edit_obj.back_to_profile()
        self.message=self.edit_obj.confirm_details()
        time.sleep(2)
        if self.message==self.ran_name+self.ran_name+"san":
            self.driver.quit()
            assert True 
        else :
            assert False ,"edit details fails"
            
        
        
        