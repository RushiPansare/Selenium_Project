import test 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.ProductPage import ProductPage
from TestObjectModel.EditProdDetails import EditProdDetails
from Utilities.readProperties import ReadConfig
import random

class Test_Editproddet:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    password=ReadConfig.get_admin_password()
    
    
    
    def test_editproddet(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        self.home_obj=Home(self.driver)
        self.home_obj.click_login_button()
        time.sleep(2)
        
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.email)
        self.login_obj.set_password(self.password)
        self.login_obj.click_login()
        time.sleep(2)
        
        self.prod_obj=ProductPage(self.driver)
        self.old_value=self.prod_obj.click_on_product()
        time.sleep(2)
        
        
        self.edit_obj=EditProdDetails(self.driver)
        self.edit_obj.old_sp_data()
        time.sleep(2)
        self.edit_obj.click_on_edit()
        time.sleep(2)
        self.edit_obj.enter_price(random.randint(50,250))
        time.sleep(2)
        self.edit_obj.enter_stockprice(random.randint(200,500))
        time.sleep(2)
        self.edit_obj.click_on_save()
        time.sleep(2)
        self.new_value=self.edit_obj.confirm()
        
        if self.new_value!=self.old_value:
            assert True 
        else :
            assert False
        
        