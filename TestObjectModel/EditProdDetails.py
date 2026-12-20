from selenium import webdriver
from selenium.webdriver.common.by import By 
import random
import time 


class EditProdDetails:
    
    edit_butt_xpaths="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/table/tbody/tr/td[7]/button[1]"
    stockinput_name="stock_kg"
    priceinput_name="price_per_kg"
    save_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/form/div[2]/button[1]"
    price_xpaths="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/table/tbody/tr/td[3]"
    stock_xpaths="//*[@id='root']/div[1]/main/div/div/div[2]/div[2]/table/tbody/tr/td[6]/span"
    
    
    def __init__(self,driver):
        self.driver=driver
        
    def old_sp_data(self):
        self.stock_xlist=self.driver.find_elements(By.XPATH,self.stock_xpaths)
        self.price_xlist=self.driver.find_elements(By.XPATH,self.price_xpaths)
        
        self.num=random.randint(0,len(self.stock_xlist))
        for i in range(self.num,len(self.stock_xlist)):
            self.old_stock_value=self.stock_xlist[i].text
            self.old_price_value=self.price_xlist[i].text
            print("old stock value",self.old_stock_value)
            print("Old price value",self.old_price_value)
            break 
        return self.old_stock_value,self.old_price_value
        
    
    
    def click_on_edit(self):
        self.edit_butt_xlist=self.driver.find_elements(By.XPATH,self.edit_butt_xpaths)
        self.edit_butt_xlist[self.num].click()
        
    def enter_price(self,price):
        self.driver.find_element(By.NAME,self.priceinput_name).clear()
        time.sleep(2)
        self.driver.find_element(By.NAME,self.priceinput_name).send_keys(price)
        time.sleep(2)
    
    def enter_stockprice(self,stock):
        self.driver.find_element(By.NAME,self.stockinput_name).clear()
        time.sleep(2)
        self.driver.find_element(By.NAME,self.stockinput_name).send_keys(stock)
        time.sleep(2)
    
    def click_on_save(self):
        self.driver.find_element(By.XPATH,self.save_butt_xpath).click()
        
    def confirm(self):
        self.stock_xlist=self.driver.find_elements(By.XPATH,self.stock_xpaths)
        self.price_xlist=self.driver.find_elements(By.XPATH,self.price_xpaths)
        
        self.new_stock_value=self.stock_xlist[self.num].text
        self.new_price_value=self.price_xlist[self.num].text
        
        print("New stock value",self.new_stock_value)
        print("New price value",self.new_price_value)
        return self.new_stock_value,self.new_price_value
        
        

        
    