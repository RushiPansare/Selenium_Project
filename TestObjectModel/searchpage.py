from selenium import webdriver
from selenium.webdriver.common.by import By 


class searchpage:
    
    search_box_xpath="//*[@id='root']/div[1]/main/div/div[1]/div/input"
    fruit_confirm_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/a"
    
    
    def __init__(self,driver):
        self.driver=driver
        
    def search_fruitname(self,name):
        self.driver.find_element(By.XPATH,self.search_box_xpath).send_keys(name)
        
    




