from selenium import webdriver
from selenium.webdriver.common.by import By 

class Wrong_Cred:
    
    message_xpath="//*[@id='root']/div[1]/main/form/p[1]"
    pass_miss_not_xpath="//*[@id='root']/div[1]/main/form/p[1]"
    email_miss_notify_xpath="//*[@id='root']/div[1]/main/form/p[1]"
    
    def __init__(self,driver):
        self.driver=driver
    
    
    def confirm_wrongpass_email(self):
            try:
                self.mess=self.driver.find_element(By.XPATH,self.message_xpath).is_displayed()
                self.driver.save_screenshot(r"C:\Users\rushi\Desktop\Selenium_Project\Screenshots\test_login_email.png")
                print(self.mess)
                return self.mess
            except:
                print("False")
                return False
    
    def confirm_empty_pass(self):
            try:
                self.mess=self.driver.find_element(By.XPATH,self.pass_miss_not_xpath).is_displayed()
                self.driver.save_screenshot(r"C:\Users\rushi\Desktop\Selenium_Project\Screenshots\test_emptypass.png")
                print(self.mess)
                return self.mess
            except:
                print("False")
                return False
    
    def confirm_empty_email(self):
            try:
                self.mess=self.driver.find_element(By.XPATH,self.email_miss_notify_xpath).text
                self.driver.save_screenshot(r"C:\Users\rushi\Desktop\Selenium_Project\Screenshots\test_emptyemail.png")
                print(self.mess)
                return self.mess
            except:
                print("False")
                return False
            
    
    
    
    
        