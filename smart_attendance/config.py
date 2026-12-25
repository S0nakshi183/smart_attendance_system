# import os
# from dotenv import load_dotenv
# load_dotenv()

# class Config:
#  DB_HOST = os.getenv("DB_HOST", "localhost")
# DB_USER = os.getenv("DB_USER", "root")
# DB_PASSWORD = os.getenv("DB_PASSWORD", "")
# DB_NAME = os.getenv("DB_NAME", "smart_attendance")
# SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
# ADMIN_SIGNUP_CODE = os.getenv("ADMIN_SIGNUP_CODE", "")



# DB_PORT = int(os.getenv("DB_PORT", "3306"))
# DB_SSL_CA = os.getenv("DB_SSL_CA", "")



import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "smart_attendance")

    DB_SSL_CA = os.getenv("DB_SSL_CA", "certs/ca.pem")

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
    ADMIN_SIGNUP_CODE = os.getenv("ADMIN_SIGNUP_CODE", "")
