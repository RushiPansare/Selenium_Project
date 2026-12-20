from selenium import webdriver
from selenium.webdriver.common.by import By 
import time 


class Deleteuser:
    
    cus_butt_partialink="Customers"
    dele_perm_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/div/div[2]/button[1]"
    total_cus_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[4]/div[2]/div[1]"
    del_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/table/tbody/tr/td/button"
    
    def __init__(self,driver):
        self.driver=driver 
        
    def get_total_cust(self):
        self.old_count=int(self.driver.find_element(By.XPATH,self.total_cus_xpath).text)
        return self.old_count
    
    def go_to_customerpage(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.cus_butt_partialink).click()
        
    def dele_user(self):
        self.del_butt=self.driver.find_elements(By.XPATH,self.del_butt_xpath)
        try:
            for i in range(0,len(self.del_butt)):
                self.del_butt[0].click()
                time.sleep(2)
                self.driver.find_element(By.XPATH, self.dele_perm_xpath).click()
                break
                print("Customer deleted successfully")
        except:
            None
       
    def count_cutomer(self):
        try:
            self.ccount=int(self.driver.find_element(By.XPATH,self.total_cus_xpath).text)
            return self.ccount
        except:
            return None 
            
                
                
         
            
            
                
            
            
    