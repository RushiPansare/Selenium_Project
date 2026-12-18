import pytest 
import time 
from TestObjectModel.ChatboatPage import Chatboat
from Utilities.readProperties import ReadConfig



class Test_chatbot:
    
    baseurl=ReadConfig.get_baseurl()
    
    def test_chatboat(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.chat_obj=Chatboat(self.driver)
        self.chat_obj.open_chatbot()
        self.chat_obj.send_quest()
        time.sleep(5)
        
        self.output=self.chat_obj.confirm()
        if self.output==True :
            self.driver.quit()
            assert True 
        else:
            assert False 
    
    