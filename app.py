from flask import Flask, render_template
import config
from exts import db, migrate
import models
from flask_migrate import Migrate

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)
#用来做数据库迁移（配合 SQLAlchemy）
migrate.init_app(app, db)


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


if __name__ == '__main__':
    app.run()
