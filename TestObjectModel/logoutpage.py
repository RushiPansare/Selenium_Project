from selenium import webdriver
from selenium.webdriver.common.by import By 


class Logout:
    
    profile_butt_xpath="//*[@id='root']/div[1]/header/div[2]/div/button"
    logout_butt_xpath="//*[@id='root']/div[1]/header/div[2]/div/div/button"
    
    def __init__(self,driver):
        self.driver=driver 
        
    def click_on_profile(self):
        self.driver.find_element(By.XPATH,self.profile_butt_xpath).click()
    
    def click_on_logout(self):
        self.driver.find_element(By.XPATH,self.logout_butt_xpath).click()