import time 
import pytest 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.searchpage import searchpage
from Utilities.readProperties import ReadConfig
import random 

class Test_search:
    
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    baseurl=ReadConfig.get_baseurl()
    fruit=ReadConfig.get_fruits_name()
    
    
    def test_searchprod(self,setup):
        
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        home_obj=Home(self.driver)
        home_obj.click_login_button()
        time.sleep(1)
        login_obj=LoginPage(self.driver)
        login_obj.set_email(self.email)
        login_obj.set_password(self.password)
        login_obj.click_login()
        time.sleep(2)
        self.num=random.randint(0,11)
        search_obj=searchpage(self.driver)

        search_obj.search_fruitname(self.fruit[self.num])
        time.sleep(5)
        
        
    