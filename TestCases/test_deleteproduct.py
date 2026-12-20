import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.DashboardPage import Dashboard
from TestObjectModel.ProductPage import ProductPage
from TestObjectModel.Deleteproduct import deleteprod
from Utilities.readProperties import ReadConfig

class Test_deleprod:
    
    email=ReadConfig.get_admin_emial()
    password=ReadConfig.get_admin_password()
    baseurl=ReadConfig.get_baseurl()
    
    def test_deleteprod(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        home_obj=Home(self.driver)
        home_obj.click_login_button()
        time.sleep(1)
        
        login_obj=LoginPage(self.driver)
        time.sleep(1)
        login_obj.set_email(self.email)
        login_obj.set_password(self.password)
        login_obj.click_login()
        time.sleep(1)
        
        self.delprod_obj=deleteprod(self.driver)
        self.old_prod_count=self.delprod_obj.get_prod_count()
        
        time.sleep(1)
        
        prod_obj=ProductPage(self.driver)
        prod_obj.click_on_product()
        time.sleep(2)
   
        self.delprod_obj.del_product()
        time.sleep(2)
        self.dash_obj=Dashboard(self.driver)
        self.dash_obj.go_to_dashboard()
        time.sleep(2)
        self.new_count=self.delprod_obj.confirm_proddel()
        if self.new_count<self.old_prod_count:
            assert True 
        else :
            assert False
            
        
        
        
        
        
        
        
         