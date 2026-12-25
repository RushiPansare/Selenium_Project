import json

class ReadJson:
    
    @staticmethod
    def read_json_data():
        file=open (r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\login_data.json","r") 
        data=json.load(file)
        file.close()
       
        return data 
    
    @staticmethod
    def read_json():
        file=open(r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\register_data.json","r")
        data=json.load(file)
        file.close()
        
        return data 
    
    @staticmethod
    def read_password_json():
        file=open(r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\forgetpassword_data.json","r")
        data=json.load(file)
        file.close()
        
        return data 
    
    @staticmethod
    def read_changepassword_json():
        file=open(r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\changepassword_data.json","r")
        data=json.load(file)
        file.close()
        
        return data 
    
    @staticmethod
    def read_addproduct_json():
            file=open(r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\addproduct_data.json","r")
            data=json.load(file)
            file.close()
            
            return data 
        
    
    
    
    
    