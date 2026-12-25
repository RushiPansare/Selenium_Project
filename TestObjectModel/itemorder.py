from selenium import webdriver
from selenium.webdriver.common.by import By 
import time
import random

class OrderItem :
    
    #Locators 
    search_box_xpath="//*[@id='root']/div[1]/main/div/div[1]/div/input"
    addtocart_butt_xpath="//*[@id='root']/div[1]/main/div/div[2]/div[1]/div/div[3]/button"
    cart_button_xpath="//*[@id='root']/div[1]/header/div[2]/button[1]"
    procced_to_butt_xpath="//*[@id='root']/div[1]/main/div/div[2]/button"
    full_name_txt_xpath="//*[@id='root']/div[1]/main/div/form/input[1]"
    mobno_txt_xpath="//*[@id='root']/div[1]/main/div/form/input[2]"
    address_txt_name="address"
    city_txt_xpath="//*[@id='root']/div[1]/main/div/form/input[3]"
    pincode_txt_xpath="//*[@id='root']/div[1]/main/div/form/input[4]"
    pay_butt_xpath="//*[@id='root']/div[1]/main/div/form/button"
    dow_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[3]/button"
    order_status_xpath="//*[@id='root']/div[1]/main/div/div/div[1]/h2"
    add_to_cart_butt_xpath="//*[@id='root']/div[1]/main/div/div[2]/div/div/div/button"
    removeItem_button_xpath="//*[@id='root']/div[1]/main/div/div[1]/button"
    cart_empty_mess_xpath="//*[@id='root']/div[1]/main/div/p"
    increase_quantity_butt_xpaths="//*[@id='root']/div[1]/main/div/div[1]/div[2]/button[2]"
    
    fruit_price_xpaths="//*[@id='root']/div[1]/main/div/div[1]/div[1]/p"
    total_price_xpaths="//*[@id='root']/div[1]/main/div/div[1]/b"
    quantity_value_xpath="//*[@id='root']/div[1]/main/div/div[1]/div[2]/span"
    
    def __init__(self,driver):
        self.driver=driver
        
    #actionItems 
    
    def click_on_search(self,fruitname):
        self.driver.find_element(By.XPATH,self.search_box_xpath).send_keys(fruitname)
        time.sleep(2)
        
    def click_on_addtocart(self):
        self.driver.find_element(By.XPATH,self.addtocart_butt_xpath).click()
        
    def click_on_cartbutt(self):
        self.driver.find_element(By.XPATH,self.cart_button_xpath).click()
        
    def click_on_checkout(self):
        self.driver.find_element(By.XPATH,self.procced_to_butt_xpath).click()
        
    def fill_details(self,fullname,mobno,address,city,pincode):
        self.driver.find_element(By.XPATH,self.full_name_txt_xpath).send_keys(fullname)
        self.driver.find_element(By.XPATH,self.mobno_txt_xpath).send_keys(mobno)
        self.driver.find_element(By.NAME,self.address_txt_name).send_keys(address)
        self.driver.find_element(By.XPATH,self.city_txt_xpath).send_keys(city)
        self.driver.find_element(By.XPATH,self.pincode_txt_xpath).send_keys(pincode)
        
    def click_on_pay(self):
        self.driver.find_element(By.XPATH,self.pay_butt_xpath).click()
        
    def download_recipet(self):
        self.driver.find_element(By.XPATH,self.dow_butt_xpath).click()
        
    def increase_quantity(self):
        # self.num=random.randint(0,11)
        for i in range(0,self.num):
            self.driver.find_element(By.XPATH,self.increase_quantity_butt_xpaths).click()
            time.sleep(2)
            # self.list[i].click()
        
        
    def addfruitintocart(self):
        self.num=random.randint(0,11)
        print("Genrated random num",self.num)
        self.list=self.driver.find_elements(By.XPATH,self.add_to_cart_butt_xpath)
        self.list[self.num].click()
        
    def removeCart_Item(self):
        self.driver.find_element(By.XPATH,self.removeItem_button_xpath).click()
        
        
    # def tes
        
    def confirm_order(self):
        try:
            self.message=self.driver.find_element(By.XPATH,self.order_status_xpath).text 
            return self.message 
        except :
            return None 
    
    def remove_item_confirm(self):
        try:
            self.message=self.driver.find_element(By.XPATH,self.cart_empty_mess_xpath).text 
            print(self.message)
            return self.message 
        except :
            return None 
        
    def increase_quantity_confirm(self):
        
        self.quantity_text=self.driver.find_element(By.XPATH,self.quantity_value_xpath).text
        self.quantity = float(self.quantity_text.split()[0])
        print("Quantity",self.quantity)
        
        self.fruit_price_text=self.driver.find_element(By.XPATH,self.fruit_price_xpaths).text
        self.fruit_price=float(self.fruit_price_text.replace("₹","").split()[0])
        print("Fruit Price",self.fruit_price)   
         
        self.expected_total_price=float(self.fruit_price*self.quantity)
        print("Expected Fruit Total Price",float(self.expected_total_price))
         
        self.total_fruit_text=self.driver.find_element(By.XPATH,self.total_price_xpaths).text
        self.actual_total_price=float(self.total_fruit_text.replace("₹","").split()[0])
        print("Actual Total Price ",self.actual_total_price)
        
        if self.actual_total_price==self.expected_total_price:
            return True 
        else:
            return False 
     