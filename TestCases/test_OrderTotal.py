import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.itemorder import OrderItem
from TestObjectModel.RegistrationPage import Register
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string 


class TestRemoveitem:
    
    baseurl=ReadConfig.get_baseurl()
    name=randomemail_string.random_name()
    email=randomemail_string.random_email_genrator()
    password=randomemail_string.random_password()
    
    
    def test_increase_quantity(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        self.reg_obj=Register(self.driver)
        self.reg_obj.set_fullname(self.name)
        self.reg_obj.set_emailID(self.email)
        self.reg_obj.set_password(self.password)
        time.sleep(2)
        self.reg_obj.click_register_butt()
        time.sleep(3)
        
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password(self.password)
        time.sleep(1)
        self.login_obj.click_login()
        time.sleep(2)
        self.order_obj=OrderItem(self.driver)
        self.order_obj.addfruitintocart()
        time.sleep(2)
        self.order_obj.click_on_cartbutt()
        time.sleep(2)
        self.order_obj.increase_quantity()
        time.sleep(5)
        self.mess=self.order_obj.increase_quantity_confirm()
        assert self.mess==True 
        
      
       
        
        
