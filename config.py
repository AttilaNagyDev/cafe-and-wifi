import os
from dotenv import load_dotenv
load_dotenv()


class Config:

    # App SECRET Key
    SECRET_KEY = os.getenv("APP_SECRET_KEY")

    # Database Configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DB.URI', 'sqlite:///cafes.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
