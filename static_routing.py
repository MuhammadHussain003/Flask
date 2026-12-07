from flask import Flask

app = Flask("__name__")

app.route("/")

def home():
    return "Home Page"

app.route("/about")

def about():
    return "About Us"

def Contact():
    return "Contact Us"

if __name__ == "__main__":

    app.run(debug=True)
    


