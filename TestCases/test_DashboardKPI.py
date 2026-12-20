import time 
import pytest 
from TestObjectModel.HomePage import Home
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.DashboardPage import Dashboard
from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen


class Test_KPI:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    password=ReadConfig.get_admin_password()
    
    def test_dashboardKPI(self,setup):
       self.driver=setup
       self.driver.get(self.baseurl)
       self.driver.maximize_window()
       time.sleep(2)
       self.home_obj=Home(self.driver)
       self.home_obj.click_login_button()
       time.sleep(2)
       
       self.login_obj=LoginPage(self.driver)
       self.login_obj.set_email(self.email)
       self.login_obj.set_password(self.password)
       self.login_obj.click_login()
       time.sleep(2)
       
       kpi_obj=Dashboard(self.driver)
       time.sleep(2)
       kpi_obj.goto_total_revenuKpi()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_revenuKpi()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_orderKPI()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_ordertoDeliver()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_customerKPI()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_prodKPI()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(1)
       kpi_obj.goto_total_lowstockKPI()
       time.sleep(1)
       kpi_obj.go_to_dashboard()
       time.sleep(2)
       
       self.out=kpi_obj.confirm()
       if self.out==True :
          assert True 
       else: 
         assert False 
       
    #    assert 
       
       
       
       
    
       
       