from selenium import webdriver
from selenium.webdriver.common.by import By 
import time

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
        
    def confirm_order(self):
        try:
            self.message=self.driver.find_element(By.XPATH,self.order_status_xpath).text 
            return self.message 
        except :
            return None 