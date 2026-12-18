import pytest 
import time 
from TestObjectModel.ChatboatPage import Chatboat
from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen


class Test_chatbot:
    
    baseurl=ReadConfig.get_baseurl()
    logger=LogGen.loggen()
    
    def test_chatboat(self,setup):
        self.driver=setup
        self.logger.info("---Browser Launching-----")
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.chat_obj=Chatboat(self.driver)
        self.chat_obj.open_chatbot()
        self.logger.info("---Chatboat opened---")
        self.chat_obj.send_quest()
        self.logger.info("----Question send ----")
        time.sleep(5)
        self.logger.info("---User has asked question to chatboat----")
        
        self.output=self.chat_obj.confirm()
        if self.output==True :
            self.driver.quit()
            assert True 
        else:
            assert False 
    
    