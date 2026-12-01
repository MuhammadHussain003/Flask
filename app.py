from flask import Flask

app = Flask("__name__")

@app.route("/")

def home():
    return "Hello Hussain"

app.run(debug=True)