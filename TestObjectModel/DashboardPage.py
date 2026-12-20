from selenium import webdriver
from selenium.webdriver.common.by import By 


class Dashboard:
    
    total_revenueKPI_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[1]/span"
    total_orderKPI_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[2]/span"
    total_del_orderKPI_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[3]/span"
    total_customerKPI_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[4]/span"
    total_prodKPI_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[5]/span"
    lowstock_kpi_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/div[1]/a[6]/span"
    dashboard_butt_parlink="Dashboard"
    dashbtitle_xpath="//*[@id='root']/div[1]/main/div/div/div[2]/h2"
    
    def __init__(self,driver):
        self.driver=driver
    
    def go_to_dashboard(self):
        self.driver.find_element(By.PARTIAL_LINK_TEXT,self.dashboard_butt_parlink).click()
        
    def goto_total_revenuKpi(self):
        self.driver.find_element(By.XPATH,self.total_revenueKPI_xpath).click()
    
    def goto_total_orderKPI(self):
        self.driver.find_element(By.XPATH,self.total_orderKPI_xpath).click()
        
    def goto_total_ordertoDeliver(self):
        self.driver.find_element(By.XPATH,self.total_del_orderKPI_xpath).click()
    
    def goto_total_customerKPI(self):
        self.driver.find_element(By.XPATH,self.total_customerKPI_xpath).click()
    
    def goto_total_prodKPI(self):
        self.driver.find_element(By.XPATH,self.total_prodKPI_xpath).click()
    
    def goto_total_lowstockKPI(self):
        self.driver.find_element(By.XPATH,self.lowstock_kpi_xpath).click()
    
    def confirm(self):
        try:
            self.out=self.driver.find_element(By.XPATH,self.dashbtitle_xpath).is_displayed()
            print(self.out)
            return self.out
        except:
            return None