import pytest 
import time 
from TestObjectModel.HomePage import Home
from Utilities.readProperties import ReadConfig
from TestObjectModel.loginpage import LoginPage

class Test_Login:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    
    
    
    def test_Navbar(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(2)
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password("rushi@5360")
        time.sleep(2)
        self.login_obj.click_login()
        time.sleep(2)
        
        self.out=self.login_obj.passmess_confirm()
        assert self.out==True 
        
        
      
        
        
        
    
    
