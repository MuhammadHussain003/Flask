from flask import Flask

app = Flask("__name__")

@app.route("/")

def home():
    return "Hello Hussain"

@app.route("/About")

def about():
    return "About Us"

@app.route("/Contact")

def contact():
   return "Contact Us" 


if __name__ == "__main__":
 app.run(debug=True)

