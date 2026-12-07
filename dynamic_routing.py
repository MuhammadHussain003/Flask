from flask import Flask

app = Flask("__name__")

@app.route("/")
def home():
    return "Wellcome to Home page"

@app.route("/users")
def users():
    return "Wellcome to user page"

@app.route("/users/<name>/<college>")
def user(name , college):
    return f"Hello {name} are you studying in {college}"


if __name__ == "__main__":
    
    app.run(debug = True)

