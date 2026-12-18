from selenium import webdriver
from selenium.webdriver.common.by  import By 
import time 


class Editdetails:
    
    edit_detail_LINKTEXT="Edit Details"
    fullname_text_xpath="//*[@id='root']/div[1]/main/form/input[1]"
    save_butt_xpath="//*[@id='root']/div[1]/main/form/button"
    back_to_profile_LINKTEXT="← Back to profile"
    username_xpath="//*[@id='root']/div[1]/main/div/h2"
    
    
    def __init__(self,driver):
        self.driver=driver
        
    def click_on_editdet(self):
        self.driver.find_element(By.LINK_TEXT,self.edit_detail_LINKTEXT).click()
        
    def edit_name_clear(self):
        self.driver.find_element(By.XPATH,self.fullname_text_xpath).clear
        
    def edit_name_enter(self,name):
        self.driver.find_element(By.XPATH,self.fullname_text_xpath).send_keys(name)
        
    def click_on_save_changes(self):
        self.driver.find_element(By.XPATH,self.save_butt_xpath).click()
        
    def back_to_profile(self):
        self.driver.find_element(By.LINK_TEXT,self.back_to_profile_LINKTEXT).click()
        
    def confirm_details(self):
        try:
            self.name= self.driver.find_element(By.XPATH,self.username_xpath).text
            return self.name 
        except:
           return None 
            