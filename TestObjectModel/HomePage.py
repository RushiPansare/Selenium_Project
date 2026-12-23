from selenium import webdriver 
from selenium.webdriver.common.by import By 

class Home:
    
        #locators 
        
        register_but_Link="Register"
        login_but_Link="Login"
        about_us_tab_link="About Us"
        contact_us_link="Contact Us"
        contact_uspage_title_xpath="//*[@id='root']/div[1]/main/div/div/h1"
        
        #constructor
        def __init__(self,driver):
            self.driver=driver
            
        #action items 
        
        def click_register(self):
            self.driver.find_element(By.LINK_TEXT,self.register_but_Link).click()
            
        def click_login_button(self):
            self.driver.find_element(By.LINK_TEXT,self.login_but_Link).click()
            
        def click_on_aboutus(self):
            self.driver.find_element(By.LINK_TEXT,self.about_us_tab_link).click()
        
        def click_on_contactus(self):
            self.driver.find_element(By.LINK_TEXT,self.contact_us_link).click()
            
        def confirm_contactpage(self):
            try:
                self.mess=self.driver.find_element(By.XPATH,self.contact_uspage_title_xpath).is_displayed()
                print(self.mess)
                return self.mess
            except:
                return None 
       









