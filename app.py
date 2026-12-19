# this code is from https://github.com/RajeevTripathi07/github-actions-practice/blob/main/app.py
# This is a new comment
# linting will happen
# now python will be installed
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/health')
def health():
    return 'Server is up and running'
