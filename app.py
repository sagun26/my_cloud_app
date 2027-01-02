from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>My First Cloud App wrong version</h1><p>Name: Sagun Sigdel</p><a href='/about'>About</a>"

@app.route('/about')
def about():
    return"<h1>About</h1><p> This app runs on render, a PaaS cloud.</p>"
