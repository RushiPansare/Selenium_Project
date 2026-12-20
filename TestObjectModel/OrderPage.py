from selenium import webdriver
from selenium.webdriver.common.by import By 


class OrederPage:
    
    order_butt_partiallink="Orders"
    paid_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/button[2]"
    packed_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/button[3]"
    shipped_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/button[4]"
    deliverd_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/button[5]"
    cancelled_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/button[6]"
    txt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/table/tbody/tr[1]/td[6]/span"
    
    def __init__(self,driver):
        self.driver=driver
        
    def go_to_order(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.order_butt_partiallink).click()
        
    def go_to_paidorder(self):
        self.driver.find_element(By.XPATH,self.paid_butt_xpath).click()
        
    def go_to_packedorder(self):
        self.driver.find_element(By.XPATH,self.packed_butt_xpath).click()
        
    def go_to_shippedorder(self):
        self.driver.find_element(By.XPATH,self.shipped_butt_xpath).click()
        
    def go_to_delivereddelorder(self):
        self.driver.find_element(By.XPATH,self.deliverd_butt_xpath).click()
        
    def go_to_cancelorder(self):
        self.driver.find_element(By.XPATH,self.cancelled_butt_xpath).click()
    
    def confirm_navbar(self):
            self.out=self.driver.find_element(By.XPATH,self.txt_xpath).is_displayed()
            return self.out 
       
            
        
    
    
        
    
        