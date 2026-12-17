from selenium import webdriver 
from selenium.webdriver.common.by  import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class changepassword:
    
    avtar_syb_xpath="//*[@id='root']/div[1]/header/div[2]/div/button"
    chan_pass_Linktext="Change Password"
    exist_pass_txt_xpath="//*[@id='root']/div[1]/main/form/div[1]/input"
    new_pass_txt_xpath="//*[@id='root']/div[1]/main/form/div[2]/input"
    confirm_pass_txt_xpath="//*[@id='root']/div[1]/main/form/div[4]/input"
    change_pass_butt_xpath="//*[@id='root']/div[1]/main/form/button"
    confirmation_xpath="//*[@id='root']/div[1]/main/div/h2"
    
    
    def __init__(self,driver):
        self.driver=driver 
        
    def click_on_avtar(self):
        self.driver.find_element(By.XPATH,self.avtar_syb_xpath).click()
        
    def click_on_changepass(self):
        self.driver.find_element(By.LINK_TEXT,self.chan_pass_Linktext).click()
        
    def enter_existing_pass(self,existing_pass):
        self.driver.find_element(By.XPATH,self.exist_pass_txt_xpath).send_keys(existing_pass)
    
    def enter_new_pass(self,newpass):
        self.driver.find_element(By.XPATH,self.new_pass_txt_xpath).send_keys(newpass)
    
    def enter_confirm_pass(self,confirm_passs):
            # WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.confirmation_xpath))).send_keys(confirm_pass)
        self.driver.find_element(By.XPATH,self.confirm_pass_txt_xpath).send_keys(confirm_passs)
    
    def click_changepass(self):
        self.driver.find_element(By.XPATH,self.change_pass_butt_xpath).click()
        
    def verify_pass_change(self):
        try:
            self.message=self.driver.find_element(By.XPATH,self.confirmation_xpath).is_displayed()
            return self.message
        except:
            return None 
        
        
        