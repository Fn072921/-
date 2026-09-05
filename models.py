from sqlalchemy.orm import Mapped
from werkzeug.security import generate_password_hash, check_password_hash

from exts import db

class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = db.Column(db.String(255), unique=True)
    username: Mapped[str] = db.Column(db.String(255))
    #加密的密码
    _password: Mapped[str] = db.Column(db.String(255))

    def __init__(self, *args, **kwargs):
        password = kwargs.get('password')
        if password:
            # 从kwargs中移除password，避免传给父类
            kwargs.pop('password')
        super().__init__(*args, **kwargs)
        # 通过setter设置加密密码
        self.password = password

    #password 是一个属性（property），对外提供接口
    @property
    def password(self):
        # 获取加密后的密码
        return self._password

    @password.setter
    def password(self, raw_password):
        # 自动加密
        self._password = generate_password_hash(raw_password)

    def check_password(self, raw_password):
        # 验证密码是否正确
        return check_password_hash(self.password, raw_password)