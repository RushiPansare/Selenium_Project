from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import Select
import random


class Orderstatus:
    
    
    view_button_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/table/tbody/tr/td[8]/button"
    drop__down_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[4]/div/select"
    save_status_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[4]/div/div[2]/button[1]"
    status_txt_xpaths="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/table/tbody/tr/td[6]/span"
    
    
    def __init__(self,driver):
        self.driver=driver 
        
    def old_status(self):
        self.old_st_text=self.driver.find_elements(By.XPATH,self.status_txt_xpaths)
        self.num=random.randint(0,len(self.old_st_text))
        for i in range(self.num,len(self.old_st_text)):
            self.old_status=self.old_st_text[i].text
            break
        return self.old_status
        
        
    def click_on_veiw(self):
        self.butt=self.driver.find_elements(By.XPATH,self.view_button_xpath)
        for i in range(self.num,len(self.butt)):
            self.butt[i].click()
            break
          
    def click_on_dropdown(self):
        self.drop=Select(self.driver.find_element(By.XPATH,self.drop__down_xpath))
        self.drop.select_by_index(random.randint(0,4))
    
    def click_on_savebutt(self):
        self.driver.find_element(By.XPATH,self.save_status_xpath).click()
        
    def confirm(self):
        try:
            self.new_status=self.driver.find_elements(By.XPATH,self.status_txt_xpaths)
            self.n_status=self.new_status[self.num].text
            print("old_status",self.old_status)
            print("New status",self.n_status)
    
            return self.n_status
       
        except Exception as e:
            print("Error:", e)
            return None