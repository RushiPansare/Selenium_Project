import pytest 
from TestObjectModel.loginpage import LoginPage
from Utilities.customLogger import LogGen
from Utilities.readProperties import ReadConfig
from TestObjectModel.ProductPage import ProductPage
from TestObjectModel.HomePage import Home
from Utilities.ReadJson import ReadJson
import time 

class TestAddproduct:
    
    baseurl=ReadConfig.get_baseurl()
    admin_email=ReadConfig.get_admin_emial()
    admin_pass=ReadConfig.get_admin_password()
    test_data=ReadJson.read_addproduct_json()
    
      
    
    @pytest.mark.parametrize("data",test_data,ids=["Tc_01: Add product without entering stock value",
                                                   "Tc_02: Add product without entering description",
                                                   "Tc_03: Add product without entering fruit price ",
                                                   "Tc_04 Add product without entering fruitname "])
    def test_addprodcut_02(self,setup,data):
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
        
        self.prod_obj.click_on_product()
        time.sleep(2)
        self.prod_obj.click_on_addproduct()
        time.sleep(2)
        self.prod_obj.enter_fruit_details(data["fruitname"],data["description"],data["price"],data["discount"],data["stock"],data["path"])
        time.sleep(2)
        self.mess=self.prod_obj.confirm_fruit_notadded2()
        
        if data["expected"]=="failure":
            if self.mess=="Save":
                assert True 
            else :
                assert False 
     
            
            
            
            
        
        
      
       
    
        
        
        
        
    
    