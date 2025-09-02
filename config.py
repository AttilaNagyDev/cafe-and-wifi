import os
from dotenv import load_dotenv
load_dotenv()


class Config:

    # App SECRET Key
    SECRET_KEY = 'Y2IzhGlXf5kk9Kn04dC592CX'

    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DB.URI', 'sqlite:///cafes.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
