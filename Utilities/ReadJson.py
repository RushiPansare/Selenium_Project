import json

class ReadJson:
    
    @staticmethod
    def read_json_data():
        file=open (r"C:\Users\rushi\Desktop\Selenium_Project\Test_Data\login_data.json","r") 
        data=json.load(file)
        file.close()
       
        return data 
    
    