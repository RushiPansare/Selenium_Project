import pytest 
import time 
from TestObjectModel.ChatboatPage import Chatboat
from Utilities.readProperties import ReadConfig


class Test_Customques:
    
    baseurl=ReadConfig.get_baseurl()
    question="how many fruits do we have for sell "
    
    
    def test_custom_que(self,setup):
        self.driver=setup 
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.chat_obj=Chatboat(self.driver)
        self.chat_obj.open_chatbot()
        time.sleep(2)
        self.chat_obj.send_cust_question(self.question)
        self.chat_obj.click_butt()
        time.sleep(11)
        
        
        self.output=self.chat_obj.confirm_cus_qu()
        if self.output==True :
            assert True 
        else :
            assert False 
            
        
        
      
    
    