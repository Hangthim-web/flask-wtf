import os 
class Config:
    SECRET_KEY = 'your_secret_key'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:thistimeforsure@localhost/flask_wtf'
    SQLALCHEMY_TRACK_MODIFICATIONS = False 
    