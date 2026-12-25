import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.itemorder import OrderItem
from Utilities.readProperties import ReadConfig


class TestRemoveitem:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    
    
    def test_removeCartItem(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(1)
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password(self.password)
        time.sleep(1)
        self.login_obj.click_login()
        time.sleep(2)
        
        order_obj=OrderItem(self.driver)
        order_obj.addfruitintocart()
        time.sleep(2)
        order_obj.click_on_cartbutt()
        time.sleep(2)
        order_obj.removeCart_Item()
        time.sleep(2)
        self.mess=order_obj.remove_item_confirm()
        time.sleep(1)
        assert self.mess=="Your cart is empty."
        
        
