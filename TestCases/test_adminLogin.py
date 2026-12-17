import pytest 
import time 
from Utilities.readProperties import ReadConfig
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.adminlogin import admin


class Test_admin:
    
    admin_email=ReadConfig.get_admin_emial()
    admin_pass=ReadConfig.get_admin_password()
    baseurl=ReadConfig.get_baseurl()
    
    
    def test_adminlogin(self,setup):
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.Home_obj=Home(self.driver)
        self.Home_obj.click_login_button()
        
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.admin_email)
        self.login_obj.set_password(self.admin_pass)
        self.login_obj.click_login()
        time.sleep(2)
        
        admin_obj=admin(self.driver)
        self.confirm=admin_obj.admin_login_confirm()
        if self.confirm==True :
            self.driver.quit()
            assert True 
        else :
            assert False ,"Unsuccessful Login"
            
            
        
        
        
        
        