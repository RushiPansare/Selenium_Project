import pytest 
# from selenium import webdriver
# from selenium.webdriver.common.by import By 
from TestObjectModel.HomePage import Home 
from TestObjectModel.loginpage import LoginPage
from Utilities.readProperties import ReadConfig
from TestObjectModel.itemorder import OrderItem
from Utilities.customLogger import LogGen
import time 

    

@pytest.mark.sanity
class Test_order:
    
    base_url=ReadConfig.get_baseurl()
    email=ReadConfig.get_email()
    password=ReadConfig.get_password()
    logger=LogGen.loggen()
    
    def test_orderfruit(self,setup):
        self.driver=setup 
        self.logger.info("---Browser Launching----")
        self.driver.get(self.base_url)
        self.driver.maximize_window()
        self.logger.info("---Application opened ---")
        
        home_obj=Home(self.driver)
        home_obj.click_login_button()
        self.logger.info("---Login page opened---")
        LoginPage_obj=LoginPage(self.driver)
        LoginPage_obj.set_email(self.email)
        LoginPage_obj.set_password(self.password)
        LoginPage_obj.click_login()
        self.logger.info("---Login Done---")
        
        orderitem_obj=OrderItem(self.driver)
        self.logger.info("----user searched fruits---")
        orderitem_obj.click_on_search("Apple")
        time.sleep(2)
        
        orderitem_obj.click_on_addtocart()
        time.sleep(2)
        self.logger.info("---fruit added to cart----")
        orderitem_obj.click_on_cartbutt()
        time.sleep(2)
        orderitem_obj.click_on_checkout()
        time.sleep(2)
        self.logger.info("--processing to checkout---")
        orderitem_obj.fill_details("Rushi",8975894047,"At post Bahul","Pune","410501")
        time.sleep(2)
        orderitem_obj.click_on_pay()
        self.logger.info("----order done successfully---")
        time.sleep(2)
        orderitem_obj.download_recipet()
        self.text=orderitem_obj.confirm_order()
        self.logger.info("----usre downloaded reciept---")
        
        if self.text=="Order placed successfully!":
            self.driver.quit()
            assert True 
        else :
            self.driver.quit()
            assert False ,"order unsuccessful"
        
        
        
        
        
        
