from selenium import webdriver 
from selenium.webdriver.common.by import By 
import time 

class LoginPage:
    
    txt_email_xpath="//*[@id='root']/div[1]/main/form/input"
    txt_pass_xpath="//*[@id='root']/div[1]/main/form/div/input"
    butt_login_xpath="//*[@id='root']/div[1]/main/form/button"
    txt_titlepage_xpath="//*[@id='root']/div[1]/main/div/div[1]/h2"
    pass_mess_xapth="//*[@id='root']/div[1]/main/form/p[2]"  #at least one uppercase contain message xpath
    
    def __init__(self,driver):
        self.driver=driver
        
    def set_email(self,email):
        self.driver.find_element(By.XPATH,self.txt_email_xpath).send_keys(email)
        
    def set_password(self,password):
        self.driver.find_element(By.XPATH,self.txt_pass_xpath).send_keys(password)
        
    def click_login(self):
        self.driver.find_element(By.XPATH,self.butt_login_xpath).click()
        time.sleep(2)
        
    def login_confirm(self):
        try :
            self.title=self.driver.find_element(By.XPATH,self.txt_titlepage_xpath).text
            return self.title
          
            
        except:
            return None 
    
    def passmess_confirm(self):
            self.mess=self.driver.find_element(By.XPATH,self.pass_mess_xapth).is_displayed()
            print(self.mess)
            return self.mess

        
        
    
