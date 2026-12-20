from selenium import webdriver
from selenium.webdriver.common.by import By

class Logout:
    
    logut_butt_xpath="//*[@id='root']/div[1]/header/div[2]/div/div/button"
    login_name_xpath="//*[@id='root']/div[1]/main/form/h2"
    admin_logout_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[1]/button"
    
    def __init__(self,driver):
        self.driver=driver 
        
    def click_on_logout(self):
        self.driver.find_element(By.XPATH,self.logut_butt_xpath).click()
    
    def admin_logout(self):
        self.driver.find_element(By.XPATH,self.admin_logout_butt_xpath).click()
    
    def confirm(self):
        try :
            self.message=self.driver.find_element(By.XPATH,self.login_name_xpath).is_displayed()
            return self.message
        except:
            return None 
        
            
        
        