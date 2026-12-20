from selenium import webdriver
from selenium.webdriver.common.by import By 

class deleteprod:
    
    del_buttons_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/table/tbody/tr/td[7]/button[2]"
    prod_count_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[5]/div[2]/div[1]"
    
    def __init__(self,driver):
        self.driver=driver
    
    def get_prod_count(self):
        self.old_prod_count=int(self.driver.find_element(By.XPATH,self.prod_count_xpath).text)
        return self.old_prod_count
    
    def del_product(self):
        self.driver.find_element(By.XPATH,self.del_buttons_xpath).click()
        self.alert=self.driver.switch_to.alert
        self.alert.accept()
        
    def confirm_proddel(self):
        self.new_prod_count=int(self.driver.find_element(By.XPATH,self.prod_count_xpath).text)
        print("old count",self.old_prod_count)
        print("new count,self",self.new_prod_count)
        return self.new_prod_count
    
    