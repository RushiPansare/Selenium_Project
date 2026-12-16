from selenium import webdriver
from selenium.webdriver.common.by import By 

class Register:
    
    txt_fullname_xpath="//*[@id='root']/div[1]/main/form/input[1]"
    txt_email_xpath="//*[@id='root']/div[1]/main/form/input[2]"
    txt_password_xpath="//*[@id='root']/div[1]/main/form/div/input"
    register_butt_xpath="//*[@id='root']/div[1]/main/form/button"
    confirm_message_xpath="//*[@id='root']/div[1]/main/form/h2"
 
    
    
    def __init__(self,driver):
        self.driver=driver
        
        
    def set_fullname(self,fullname):
        self.driver.find_element(By.XPATH,self.txt_fullname_xpath).send_keys(fullname)
        
    def set_emailID(self,email):
        self.driver.find_element(By.XPATH,self.txt_email_xpath).send_keys(email)
        
    def set_password(self,password):
        self.driver.find_element(By.XPATH,self.txt_password_xpath).send_keys(password)
        
    def click_register_butt(self):
        self.driver.find_element(By.XPATH,self.register_butt_xpath).click()
        
    def confirmation_message(self):
        try:
            return self.driver.find_element(By.XPATH,self.confirm_message_xpath).text
        except:
            return None
    
    
    