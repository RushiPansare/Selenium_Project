from selenium import webdriver 
from selenium.webdriver.common.by  import By 
import time 


class ProductPage:
    
    product_butt_LINKTEXT="Products"
    addprod_butt_XPATH="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/div/button"
    fruitname_txt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/form/input[1]"
    descriptio_name="description"
    price_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/form/div[1]/input[1]"
    discountper_name="discount_percent"
    stock_input_name="stock_kg"
    imgfile_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/form/input[3]"
    save_butt_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[3]/form/div[2]/button[1]"
    total_fruit_no_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[5]/div[2]/div[1]"
    dashboard_page_LINKTEXT="Dashboard"
    

    def __init__(self,driver):
        self.driver=driver
        
    def get_total_fruit_count(self):
        self.oldcount=int(self.driver.find_element(By.XPATH,self.total_fruit_no_xpath).text)
        return self.oldcount
        
    def click_on_product(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.product_butt_LINKTEXT).click()
    
    def click_on_addproduct(self):
        self.driver.find_element(By.XPATH,self.addprod_butt_XPATH).click()
        
    def enter_fruit_details(self,fruitname,descr,price,disc,stock, filepath):
        self.driver.find_element(By.XPATH,self.fruitname_txt_xpath).send_keys(fruitname)
        time.sleep(1)
        self.driver.find_element(By.NAME,self.descriptio_name).send_keys(descr)
        self.driver.find_element(By.XPATH,self.price_butt_xpath).send_keys(price)
        self.driver.find_element(By.NAME,self.discountper_name).send_keys(disc)
        self.driver.find_element(By.NAME,self.stock_input_name).send_keys(stock)
        self.driver.find_element(By.XPATH,self.imgfile_xpath).send_keys(filepath)
        time.sleep(2)
        self.driver.find_element(By.XPATH,self.save_butt_xpath).click()
        
    def go_to_deshboard_page(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.dashboard_page_LINKTEXT).click()
        
    def confirm_fruit_added(self):
        try:
            self.new_fruitno_count=int(self.driver.find_element(By.XPATH,self.total_fruit_no_xpath).text)
            return self.new_fruitno_count
        except:
            return None 
    
    def confirm_fruit_notadded2(self):
        try:
            self.mess=self.driver.find_element(By.XPATH,self.save_butt_xpath).text 
            print(self.mess)
            return self.mess
        except:
            return None  
        
       

