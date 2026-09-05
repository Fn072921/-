import random
import string
from models import User, Vegetable, VegetableCategory, EmailCode
from flask import Flask, render_template, request, jsonify
import config
from exts import db, migrate, mail
from flask_mail import  Message

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)
#用来做数据库迁移（配合 SQLAlchemy）
migrate.init_app(app, db)

mail.init_app(app)


@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/detail')
def detail():
    return render_template('detail.html')

@app.route('/pub')
def pub():
    return render_template('pub.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/email/code')
def email_code():
    email = request.args.get('email')
    if not email:
        return jsonify({"result": False, "message": "请传入邮箱！"})

    # 生成验证码
    source = string.digits * 4
    code = "".join(random.sample(source, 4))
    message = Message(
        subject="【知了蔬菜供应商】注册验证码",
        recipients=[email],
        body=f"【知了蔬菜供应商】注册验证码：{code}"
    )
    try:
        mail.send(message)
    except Exception as e:
        return jsonify({"result": False, "message": str(e)})
    code_mail = EmailCode(code=code, email=email)
    #同步到数据库中
    db.session.add(code_mail)
    db.session.commit()

    return jsonify({'result': True, 'message': None})



if __name__ == '__main__':
    app.run()
