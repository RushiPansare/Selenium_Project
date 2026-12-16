import pytest 
from selenium import webdriver
from TestObjectModel.HomePage import Home 
from TestObjectModel.RegistrationPage import Register
from Utilities import randomemail_string 
from Utilities.readProperties import ReadConfig
import os
import time
from Utilities.customLogger import LogGen      #It is for log genrations 


class TestRegister:
    baseurl=ReadConfig.get_baseurl()
    logger=LogGen.loggen()  #calling loggen method to genrate logs 
   
    @pytest.mark.regression()
    @pytest.mark.sanity
    def test_register(self,setup):
        self.baseurl="http://localhost:5173/"  
        self.logger.info("Test registration started ")
        self.driver=setup       
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        self.logger.debug("**** Launching application **")
        time.sleep(2)
            
        self.home=Home(self.driver)
        self.home.click_register()
        self.logger.debug("clicking on register button")
            
        self.reg=Register(self.driver)
        self.logger.info("Entering Details for registeration        ")
        self.reg.set_fullname("sudhirmanhe")
        self.email=randomemail_string.random_email_genrator()
        self.reg.set_emailID(self.email)
        self.reg.set_password("Sudhimane@63737")
        self.reg.click_register_butt()
        time.sleep(4)
        
        self.confirm=self.reg.confirmation_message()
        if self.confirm=="Login":
            self.driver.close()
            self.logger.debug("**** test_001 test_registeration completed")
            assert True ,"Registration successful"
        else:
            #caputring screenshot of failured test Cases 
            self.driver.save_screenshot(os.path.abspath(os.curdir)+"\\Screenshots\\"+"test1_register.png")
            self.driver.close()
            self.logger.debug("**** test_001 test_registeration failed")
            assert False ,"Registration Failed"
            self.logger.info("**** test_001 test_registeration completed")
                
                