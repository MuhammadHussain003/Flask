from flask import Flask

app = Flask("__name__")

@app.route("/users")
def users():
    return "Wellcome to user page"

@app.route("/users/<name>")
def user(name):
    return f"Hello {name}"


if __name__ == "__main__":
    
    app.run(get = True)

