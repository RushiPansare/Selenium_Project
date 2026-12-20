from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import Select
import random
import time 


class GiveReview:
    
    fruit_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/div/a"    #24 element matching 
    drop_down_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/select"
    reviewinput_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/input"
    post_butt_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/button"
    no_review_comm_yet_xpath="//*[@id='root']/div[1]/main/div/div[2]/p"
    review_count="//*[@id='root']/div[1]/main/div/div[2]/div/div/div/span[2]"
    
    def __init__(self,driver):
        self.driver=driver
        
    def click_on_fruit(self):
        self.fruit=self.driver.find_elements(By.XPATH,self.fruit_xpath)
        self.num=random.randint(1,12)               #genrate random number 
        for i in range(self.num,len(self.fruit)):
            self.fruit[i].click()
            break   
    def give_review(self,num,review):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        self.drop=Select(self.driver.find_element(By.XPATH,self.drop_down_xpath))
        self.drop.select_by_index(num)
        self.driver.find_element(By.XPATH,self.reviewinput_xpath).send_keys(review)
        self.driver.find_element(By.XPATH,self.post_butt_xpath).click()
        
    # def confirm_re(self):
    #     self.out=self.driver.find_element(By.XPATH,self.no_review_comm_yet_xpath).is_displayed()
    #     return self.out 

        
        
        
        
    
        
        
            
            
        
    
    
    