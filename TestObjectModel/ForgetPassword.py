from selenium import webdriver
from selenium.webdriver.common.by import By 

class ForgetPassword:
    
    forget_pass_LINKTEXT="Forgot password?"
    reg_email_name="email"
    reg_pass_XPATH="//*[@id='root']/div[1]/main/form/div[1]/input"
    regpass_confirm_xpath="//input[@placeholder='Confirm new password']"
    updatepass_xpath="//*[@id='root']/div[1]/main/form/button"
    update_done_mess_xpath="//*[@id='root']/div[1]/main/div/h2"
    password_not_match_txt="//*[@id='root']/div[1]/main/div/h2"
    
    
    def __init__(self,driver):
        self.driver=driver
    
    def click_on_forgpass(self):
        self.driver.find_element(By.LINK_TEXT,self.forget_pass_LINKTEXT).click()
        
    def click_on_regemail(self,email):
        self.driver.find_element(By.NAME,self.reg_email_name).send_keys(email)
        
    def clickon_new_password(self,passw):
        self.driver.find_element(By.XPATH,self.reg_pass_XPATH).send_keys(passw)
        
    def clickon_confirm_newpass(self,conpass):
        self.driver.find_element(By.XPATH,self.regpass_confirm_xpath).send_keys(conpass)
        
    def clickon_updatepas_butt(self):
        self.driver.find_element(By.XPATH,self.updatepass_xpath).click()
    
    def confirm(self):
        try :
            return self.driver.find_element(By.XPATH,self.update_done_mess_xpath).text 
        except:
            return None 
    
    # def confirm_mismatch_pass(self):
    #     try:
    #         self.mess=self.driver.find_element(By.XPATH,self.password_not_match_txt).text
    #         print(self.mess)
    #         return self.mess
    #     except:
    #        return None 
        
        
    
        
        
    
    