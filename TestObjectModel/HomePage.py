from selenium import webdriver 
from selenium.webdriver.common.by import By 

class Home:
    
        #locators 
        
        register_but_Link="Register"
        login_but_Link="Login"
        
        
        #constructor
        def __init__(self,driver):
            self.driver=driver
            
        #action items 
        
        def click_register(self):
            self.driver.find_element(By.LINK_TEXT,self.register_but_Link).click()
            
        def click_login_button(self):
            self.driver.find_element(By.LINK_TEXT,self.login_but_Link).click()









