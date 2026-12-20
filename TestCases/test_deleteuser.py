import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.DeleteuserPage import Deleteuser
from TestObjectModel.ProductPage import ProductPage

from Utilities.readProperties import ReadConfig

class Test_deletuser:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    passw=ReadConfig.get_admin_password()
    
    def test_deleteuser(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password(self.passw)
        self.login_obj.click_login()
        time.sleep(2)
        self.del_obj=Deleteuser(self.driver)
        self.old_count_c=self.del_obj.get_total_cust()
        
        self.dele_cus_obj=Deleteuser(self.driver)
        self.dele_cus_obj.go_to_customerpage()
        time.sleep(2)
        self.dele_cus_obj.dele_user()
        time.sleep(2)
        
        self.pro_obj=ProductPage(self.driver)
        self.pro_obj.go_to_deshboard_page()
        time.sleep(2)
        self.newcount=self.del_obj.count_cutomer()
        if self.old_count_c>self.newcount:
            self.driver.quit()
            assert True 
        else :
            assert False,"user is not deleted"
        
    