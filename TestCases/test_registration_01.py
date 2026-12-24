import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.RegistrationPage import Register
from Utilities.Read_Json_2 import ReadJson_registerData
from Utilities.readProperties import ReadConfig


class Test_register:
    
    baseurl=ReadConfig.get_baseurl()
    test_data=ReadJson_registerData.read_json()
    
    @pytest.mark.parametrize("data",test_data,ids=["TC_01: Register with empty fullname",
                                                   "TC_02 : Register with empty emial",
                                                   "TC_03: Register with empty pass",
                                                   "TC_04: Register with all empty feild",
                                                   "TC_05: Register without lowercase password letter",
                                                   "TC_06: Register without uppercase password letter",
                                                   "TC_07: Register without specail character in password ",
                                                   "TC_08: Register without number in password ",
                                                   "TC_09: Register without .com in emial"])
    def test_registration(self,setup,data):
        
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        
        self.reg_obj=Register(self.driver)
        self.reg_obj.set_fullname(data["fullname"])
        self.reg_obj.set_emailID(data["email"])
        self.reg_obj.set_password(data["password"])
        time.sleep(4)
        self.reg_obj.click_register_butt()
        time.sleep(2)
        
        self.mess=self.reg_obj.confirmation_message()
        if data["expected"]=="Success":
            
            if self.mess=="Login":
                assert True ,"Register done"
            else:
                assert False ,"invalid credentail Try again !"
        else:
            if self.mess!="Login" :
                assert True 
                
            else :
                assert False ,"Test case failed "
                
                
                          
            
        
    

