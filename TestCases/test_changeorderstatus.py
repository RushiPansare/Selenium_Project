import pytest
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.OrderPage import OrederPage
from TestObjectModel.Orderstatus import Orderstatus
from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen

class Test_Orderstatus:
    
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    password=ReadConfig.get_admin_password()
    
    
    def test_orderstatus(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password(self.password)
        self.login_obj.click_login()
        time.sleep(2)
        
        self.orde_obj=OrederPage(self.driver)
        self.orde_obj.go_to_order()
        time.sleep(2)
        self.ord_status=Orderstatus(self.driver)
        self.old_status=self.ord_status.old_status()
        time.sleep(2)
        self.ord_status.click_on_veiw()
        time.sleep(2)
        self.ord_status.click_on_dropdown()
        time.sleep(2)
        self.ord_status.click_on_savebutt()
        time.sleep(4)
        self.new_status=self.ord_status.confirm()
        if self.new_status!=self.old_status:
            assert True 
        else :
            assert False ,"Status did not change"
        
        
        
