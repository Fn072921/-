from datetime import datetime
from typing import List
from sqlalchemy import Integer, Text, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from werkzeug.security import generate_password_hash, check_password_hash

from exts import db

class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email: Mapped[str] = db.Column(db.String(255), unique=True)
    username: Mapped[str] = db.Column(db.String(255))
    #加密的密码
    _password: Mapped[str] = db.Column(db.String(255))

    vegetables: Mapped[List['Vegetable']] = relationship('Vegetable', back_populates="publisher")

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

class VegetableCategory(db.Model):
    __tablename__ = 'vegetable_category'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))

    vegetables: Mapped[List["Vegetable"]] = relationship("Vegetable", back_populates="category")


class Vegetable(db.Model):
    __tablename__ = 'vegetable'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    content: Mapped[str] = mapped_column(Text)
    price: Mapped[float] = mapped_column(Float)
    picture: Mapped[str] = mapped_column(String(200))
    mobile: Mapped[str] = mapped_column(String(20))
    place: Mapped[str] = mapped_column(String(100))
    provider: Mapped[str] = mapped_column(String(100))
    pub_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("vegetable_category.id"))
    category: Mapped[VegetableCategory] = relationship("VegetableCategory", back_populates="vegetables")

    publisher_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"))
    publisher: Mapped[User] = relationship("User", back_populates="vegetables")

class EmailCode(db.Model):
    __tablename__ = 'email_code'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(10))
    email: Mapped[str] = mapped_column(String(100))
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
