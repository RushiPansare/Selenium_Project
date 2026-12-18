from selenium import webdriver
from selenium.webdriver.common.by import By 

class Chatboat :
    
    que_butt_xpath="//*[@id='root']/div[1]/div/div[2]/div[2]/button[1]"
    bot_xpath="//*[@id='root']/div[1]/button/span[2]"
    ans_xpath="//*[@id='root']/div[1]/div/div[2]/div[3]"
    ques_input_xpath="//*[@id='root']/div[1]/div/form/input"
    send_butt="//*[@id='root']/div[1]/div/form/button"
    ans_cust_xpath="//*[@id='root']/div[1]/div/div[2]/div[3]"
    
    def __init__(self,driver):
        self.driver=driver
    
    def open_chatbot(self):
        self.driver.find_element(By.XPATH,self.bot_xpath).click()
    
    def send_quest(self):
        self.driver.find_element(By.XPATH,self.que_butt_xpath).click()
    
    def send_cust_question(self,question):
        self.driver.find_element(By.XPATH,self.ques_input_xpath).send_keys(question)
        
    def click_butt(self):
        self.driver.find_element(By.XPATH,self.send_butt).click()
    
    def confirm(self):
        try:
            self.ans=self.driver.find_element(By.XPATH,self.ans_xpath).is_displayed()
            return self.ans
        except:
            return None 
    
    def confirm_cus_qu(self):
        try:
            self.message=self.driver.find_element(By.XPATH,self.ans_cust_xpath).is_displayed()
            return self.message
        except:
            return None 
    
            
        