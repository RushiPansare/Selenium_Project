import json 

class ReadJson_registerData:
    
    
    @staticmethod
    def read_json():
        file=open(r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\register_data.json","r")
        data=json.load(file)
        file.close()
        
        return data 