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
    
    @staticmethod
    def get_admin_emial():
        admin_email=config.get('commonInfo','admin_email')
        return admin_email
        
    @staticmethod
    def get_admin_password():
        admin_password=config.get('commonInfo','admin_password')
        return admin_password
    
    @staticmethod
    def get_fruit_name():
        fruit_name=config.get('commonInfo','fruit_name')
        return fruit_name
    
    @staticmethod
    def get_description():
        desc=config.get('commonInfo','Description')
        return desc 
    
    @staticmethod
    def get_price():
        price=config.get('commonInfo','price')
        return price 
    
    
    @staticmethod
    def get_discount():
        discount=config.get('commonInfo','Discount')
        return discount
    
    @staticmethod
    def get_stock():
        stock=config.get('commonInfo','stock')
        return stock
    
    
    @staticmethod
    def get_filepath():
        path=config.get('commonInfo','filepath')
        return path 
    
    @staticmethod
    def get_fruits_name():
        fruits_name=config.get('commonInfo','fruits_name')
        return fruits_name.split(',')

