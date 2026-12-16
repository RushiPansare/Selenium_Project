import os 
import configparser

config=configparser.RawConfigParser()
config.read(os.path.abspath(os.curdir)+"\\Configuration\\config.ini")

class ReadConfig:
    
    @staticmethod
    def get_baseurl():
        url=config.get('commonInfo','base_url')
        return url 
    
    @staticmethod
    def get_email():
        email=config.get('commonInfo','email')
        return email
    
    @staticmethod
    def get_password():
        password=config.get('commonInfo','password')
        return password
