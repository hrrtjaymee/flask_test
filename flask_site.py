from flask import Flask, render_template
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    return 'Index page'

@app.route('/hello')
@app.route('/hello/') 
@app.route('/hello/<user_name>')
def hello(user_name=None):
    # if user_name:
    #     return f'<h1>hi, {escape(user_name)}</h1>'
    # else:
    #     return '<h1>hi, world!</h1>'

    return render_template('home.html', user=user_name)
