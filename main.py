from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route('/hello/')
def hello_world1():
    return 'Hi my name is someone'

@app.route('/')
def index():
    return render_template('index.html')