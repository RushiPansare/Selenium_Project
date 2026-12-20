import pytest 
import time 
from TestObjectModel.HomePage import Home
from TestObjectModel.RegistrationPage import Register
from TestObjectModel.GiveReviewPage import GiveReview
from Utilities.readProperties import ReadConfig
from Utilities import randomemail_string
from Utilities.customLogger import LogGen
from TestObjectModel.loginpage import LoginPage


class Test_review:
    
    
    baseurl=ReadConfig.get_baseurl()
    
    
    def test_postreview(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        
        self.home_obj=Home(self.driver)
        self.home_obj.click_register()
        time.sleep(2)
        
        self.ran_name=randomemail_string.random_name()
        self.ran_email=randomemail_string.random_email_genrator()
        self.ran_pass=randomemail_string.random_password()
    
        self.reg_obj=Register(self.driver)
        self.reg_obj.set_fullname(self.ran_name)
        self.reg_obj.set_emailID(self.ran_email)
        self.reg_obj.set_password(self.ran_pass)
        time.sleep(2)
        self.reg_obj.click_register_butt()
        time.sleep(2)
        time.sleep(2)
        self.login_obj=LoginPage(self.driver)
        self.login_obj.set_email(self.ran_email)
        self.login_obj.set_password(self.ran_pass)
        self.login_obj.click_login()
        time.sleep(2)
        
        self.start=randomemail_string.random_number()
        self.review_obj=GiveReview(self.driver)
        self.review_obj.click_on_fruit()
        time.sleep(2)
        self.review_obj.give_review(self.start,"It is great food")
        time.sleep(2)
        
        # self.out=self.review_obj.confirm_re()
        # if self.out==False:
        #     self.driver.quit()
        #     assert True 
        # else :
        #     assert False ,"could't able to post review"
            
     
        
        
        
        
    
    