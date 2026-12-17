from selenium import webdriver 
from selenium.webdriver.common.by import By 



class admin:
    
    admin_xpath="//*[@id='root']/div[1]/main/div/aside/div/small"
    
    def __init__(self,driver):
        self.driver=driver
    
    def admin_login_confirm(self):
        try :
            self.message=self.driver.find_element(By.XPATH,self.admin_xpath).is_displayed()
            return self.message
        except:
            return None 