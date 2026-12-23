import pytest 
import time 
from TestObjectModel.HomePage import Home
from Utilities.readProperties import ReadConfig


class Test_Navbar:
    
    baseurl=ReadConfig.get_baseurl()
    
    
    def test_Navbar(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        home_obj=Home(self.driver)
        home_obj.click_on_aboutus()
        time.sleep(1)
        home_obj.click_on_contactus()
        time.sleep(2)
        self.mess=home_obj.confirm_contactpage()
        assert self.mess==True 
        
        
        
    
    