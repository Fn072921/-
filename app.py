from flask import Flask, render_template
import config
from exts import db
from models import User

app = Flask(__name__)
app.config.from_object(config)

db.init_app(app)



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
