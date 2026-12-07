from flask import Flask

app = Flask("__name__")

@app.route("/")
def home():
    return "welcome to home page"


#interger url converter
@app.route("/userid/<int:id>")
def user(id):
    return f"Hello userid{id}"
#String url converter
@app.route("/employee/<string:name>")
def employee(name):
    return f"Hello Mr {name}"

@app.route("/buy/<float:price>")
def product(price):
    return f"This Product may cost {price}Rupees"


if __name__ =="__main__":
    app.run(debug=True)