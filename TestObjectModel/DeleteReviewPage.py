from selenium import webdriver 
from selenium.webdriver.common.by import By 



class Reviews :
    
    review_butt_partiallinktext="Reviews"
    delete_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div/table/tbody/tr/td[6]/button"
    toast_xpath="//*[@id='root]/div[2]"
    
    def __init__(self,driver):
        self.driver=driver
        
    def go_to_review(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.review_butt_partiallinktext).click()
        
    def delete_review(self):
        self.driver.find_element(By.XPATH,self.delete_butt_xpath).click()
        self.alert=self.driver.switch_to.alert
        self.alert.accept()
        
    
    # def review_confirmed(self):
    #     try :
    #         self.output=self.driver.find_element(By.XPATH,self.delete_butt_xpath).is_displayed()
    #         return self.output
    #     except:
    #         return None 
        
        
    