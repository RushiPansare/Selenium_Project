import pytest 
from TestObjectModel.loginpage import LoginPage
from Utilities.customLogger import LogGen
from Utilities.readProperties import ReadConfig
from TestObjectModel.ProductPage import ProductPage
from TestObjectModel.HomePage import Home
from TestObjectModel.LogoutPage import Logout
import time 

class TestAddproduct:
    
    baseurl=ReadConfig.get_baseurl()
    fruitname=ReadConfig.get_fruit_name()
    desc=ReadConfig.get_description()
    price=ReadConfig.get_price()
    disc=ReadConfig.get_discount()
    stock=ReadConfig.get_stock()
    path=ReadConfig.get_filepath()
    admin_email=ReadConfig.get_admin_emial()
    admin_pass=ReadConfig.get_admin_password()
    
      
    
    
    def test_addprodcut(self,setup):
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(2)
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.admin_email)
        self.login_obj.set_password(self.admin_pass)
        self.login_obj.click_login()
        time.sleep(2)
        
        
        self.prod_obj=ProductPage(self.driver)
        self.old_count=self.prod_obj.get_total_fruit_count()
        
        self.prod_obj.click_on_product()
        time.sleep(2)
        self.prod_obj.click_on_addproduct()
        self.prod_obj.enter_fruit_details(self.fruitname,self.desc,self.price,self.disc,self.stock,self.path)
        time.sleep(2)
        self.prod_obj.go_to_deshboard_page()
        time.sleep(2)
        self.new_count=self.prod_obj.confirm_fruit_added()
        self.logout_obj=Logout(self.driver)
        self.logout_obj.admin_logout()
        
        if self.new_count>self.old_count:
            self.driver.quit()
            assert True 
        else:
            self.driver.quit()
            assert False ,"Fruit not added "
            
        
        
        
        
        
    
    