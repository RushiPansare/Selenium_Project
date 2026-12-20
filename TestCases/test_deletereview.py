import pytest 
import time 
from TestObjectModel.loginpage import LoginPage
from TestObjectModel.LogoutPage import Logout
from TestObjectModel.DeleteReviewPage import Reviews
from TestObjectModel.HomePage import Home
from Utilities.readProperties import ReadConfig
from Utilities.customLogger import LogGen

class Test_Reviews:
    
    baseurl=ReadConfig.get_baseurl()
    email=ReadConfig.get_admin_emial()
    passw=ReadConfig.get_admin_password()
    
    def test_delReview(self,setup):
        self.driver=setup
        self.driver.get(self.baseurl)
        self.driver.maximize_window()
        time.sleep(2)
        home_obj=Home(self.driver)
        home_obj.click_login_button()
        time.sleep(2)
        login_obj=LoginPage(self.driver)
        login_obj.set_email(self.email)
        login_obj.set_password(self.passw)
        login_obj.click_login()
        time.sleep(2)
        
        review_obj=Reviews(self.driver)
        review_obj.go_to_review()
        time.sleep(2)
        self.message=review_obj.delete_review()
        time.sleep(2)
        # assert self.message=="Review deleted successfully!"
        
        # self.output=review_obj.review_confirmed()
        # if self.output==False :
        #     assert True 
        # else :
        #     assert False ,"Review could not able to delete"
            