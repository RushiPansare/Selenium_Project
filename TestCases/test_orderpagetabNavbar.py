import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.OrderPage import OrederPage
from Utilities.readProperties import ReadConfig



class Test_Orderpage:
    
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    password=ReadConfig.get_admin_password()
    
    
    
    
    def test_ordertab(self,setup):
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
        
        self.order_obj=OrederPage(self.driver)
        self.order_obj.go_to_order()
        time.sleep(1)
        self.order_obj.go_to_paidorder()
        time.sleep(1)
        self.order_obj.go_to_packedorder()
        time.sleep(1)
        self.order_obj.go_to_shippedorder()
        time.sleep(1)
        self.order_obj.go_to_delivereddelorder()
        time.sleep(1)
        self.order_obj.go_to_cancelorder()
        time.sleep(3)
        self.messs=self.order_obj.confirm_navbar()
        assert self.messs==True 
        
        time.sleep(3)
        

        
        
        
    
    
    
        
        
    