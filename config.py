import os

SECRET_KEY = 'asdfzxcv213a'

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, 'media')

MYSQL_HOST = '127.0.0.1'
MYSQL_POST = 3306
MYSQL_USER = 'root'
MYSQL_PASSWORD = '123456'
MYSQL_DATABASE = 'vegetable_provider'

SQLALCHEMY_DATABASE_URI = f'mysql+mysqldb://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DATABASE}?charset=utf8'

SQLALCHEMY_TRACK_MODIFICATIONS = False

# 邮箱配置
MAIL_SERVER = "smtp.qq.com"
MAIL_USE_SSL = True
MAIL_PORT = 465
MAIL_USERNAME = "319538734@qq.com"
MAIL_PASSWORD = "itlirylfvohnbjbj"
MAIL_DEFAULT_SENDER = "319538734@qq.com"